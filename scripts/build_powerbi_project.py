"""Build the DS111 Power BI Desktop project from the Week 9 CSV interface."""

import argparse
import json
from pathlib import Path

from standardize_rentals import ROOT


NAME = "DS111_TongKet"
SCHEMA = "https://developer.microsoft.com/json-schemas/fabric/"
REPORT_SCHEMA = SCHEMA + "item/report/definition/"
TEAL = "#217571"
INK = "#172D38"
MUTED = "#435E6A"
AMOUNT = "#,0"


def write_json(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")


def column(name, data_type="string", hidden=False, **properties):
    return {"name": name, "sourceColumn": name, "dataType": data_type, "isHidden": hidden,
            "summarizeBy": "none", **properties}


def measure(name, expression, format_string=AMOUNT):
    return {"name": name, "expression": expression, "formatString": format_string}


def table(name, columns, query, measures=()):
    return {
        "name": name, "columns": columns, "measures": list(measures),
        "partitions": [{"name": name, "mode": "import", "source": {"type": "m", "expression": query}}],
        "annotations": [{"name": "PBI_ResultType", "value": "Table"}],
    }


def csv_query(filename, columns):
    m_types = {"string": "type text", "int64": "Int64.Type", "double": "type number"}
    types = ", ".join('{"' + item["name"] + '", ' + m_types[item["dataType"]] + '}' for item in columns)
    return [
        'let',
        f'    Source = Csv.Document(File.Contents(pDataFolder & "\\{filename}"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),',
        '    Headers = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),',
        f'    Typed = Table.TransformColumnTypes(Headers, {{{types}}}, "en-US")',
        'in',
        '    Typed',
    ]


def semantic_model(data_folder):
    train_columns = [
        column("listing_key", hidden=True), column("source", hidden=True), column("district", hidden=True),
        column("area_m2", "double", True), column("price_vnd", "int64", True),
    ]
    test_columns = [
        *(column(name, hidden=True) for name in ("listing_key", "group_key", "model", "source", "district", "price_band")),
        column("price_band_rank", "int64", True), column("actual_vnd", "int64", True),
        column("predicted_vnd", "double", True), column("residual_vnd", "double", True),
    ]
    train_measures = [
        measure("Số tin train", "COUNTROWS(FactTrain)"),
        measure("Diện tích trung vị (m²)", "MEDIAN(FactTrain[area_m2])", "#,0.0"),
        measure("Giá trung vị (đ/tháng)", "MEDIAN(FactTrain[price_vnd])"),
        measure("Giá/m² trung vị (đ/m²/tháng)", "MEDIANX(FactTrain, DIVIDE(FactTrain[price_vnd], FactTrain[area_m2]))"),
    ]
    test_measures = [
        measure("Số tin test", "DISTINCTCOUNT(FactTest[listing_key])"),
        measure("Số nhóm test", "DISTINCTCOUNT(FactTest[group_key])"),
        measure("MAE (đ/tháng)", "IF(HASONEVALUE(DimModel[model]), AVERAGEX(FactTest, ABS(FactTest[residual_vnd])))"),
        measure("RMSE (đ/tháng)", "IF(HASONEVALUE(DimModel[model]), SQRT(AVERAGEX(FactTest, FactTest[residual_vnd]^2)))"),
        measure("R²", [
            "IF(HASONEVALUE(DimModel[model]) && COUNTROWS(FactTest) > 1,",
            "    VAR MeanPrice = AVERAGE(FactTest[actual_vnd])",
            "    VAR SST = SUMX(FactTest, (FactTest[actual_vnd] - MeanPrice)^2)",
            "    VAR SSE = SUMX(FactTest, FactTest[residual_vnd]^2)",
            "    RETURN IF(SST > 0, 1 - DIVIDE(SSE, SST))",
            ")",
        ], "0.000"),
        measure("Phần dư TB (đ/tháng)", "IF(HASONEVALUE(DimModel[model]), AVERAGE(FactTest[residual_vnd]))"),
        measure("Giảm MAE so với mốc", [
            "VAR CurrentMAE = [MAE (đ/tháng)]",
            'VAR BaselineMAE = CALCULATE([MAE (đ/tháng)], FILTER(ALL(DimModel), DimModel[model] = "district_median"))',
            "RETURN IF(NOT ISBLANK(CurrentMAE), DIVIDE(BaselineMAE - CurrentMAE, BaselineMAE))",
        ], "0.0%"),
        measure("Cỡ mẫu", 'IF([Số tin test] > 0 && [Số tin test] < 30, "Dưới 30 tin")', ""),
    ]
    tables = [
        table("FactTrain", train_columns, csv_query("train_eda.csv", train_columns), train_measures),
        table("FactTest", test_columns, csv_query("test_predictions.csv", test_columns), test_measures),
        table("DimSource", [column("source", hidden=True), column("source_label")], [
            'let',
            '    Sources = Table.Distinct(Table.Combine({Table.SelectColumns(FactTrain, {"source"}), Table.SelectColumns(FactTest, {"source"})})),',
            '    Named = Table.AddColumn(Sources, "source_label", each if [source] = "kaggle_vietnam_house_rent" then "Kaggle" else "Phongtro123", type text)',
            'in',
            '    Named',
        ]),
        table("DimDistrict", [column("district")],
              'Table.Distinct(Table.Combine({Table.SelectColumns(FactTrain, {"district"}), Table.SelectColumns(FactTest, {"district"})}))'),
        table("DimModel", [column("model", hidden=True), column("model_label", sortByColumn="model_rank"), column("model_rank", "int64", True)], [
            '#table(type table [model=text, model_label=text, model_rank=Int64.Type], {',
            '    {"district_median", "Trung vị khu vực", 1}, {"ridge", "Ridge", 2}, {"random_forest", "Random Forest", 3}',
            '})',
        ]),
        table("DimPriceBand", [column("price_band", sortByColumn="price_band_rank"), column("price_band_rank", "int64", True)],
              'Table.Distinct(Table.SelectColumns(FactTest, {"price_band", "price_band_rank"}))'),
    ]
    relationships = [
        {"name": f"{fact}_{dimension}", "fromTable": fact, "fromColumn": field,
         "toTable": dimension, "toColumn": field, "crossFilteringBehavior": "oneDirection"}
        for fact, dimension, field in [
            ("FactTrain", "DimSource", "source"), ("FactTest", "DimSource", "source"),
            ("FactTrain", "DimDistrict", "district"), ("FactTest", "DimDistrict", "district"),
            ("FactTest", "DimModel", "model"), ("FactTest", "DimPriceBand", "price_band"),
        ]
    ]
    folder = str(data_folder).replace('"', '""')
    return {
        "compatibilityLevel": 1600,
        "model": {
            "culture": "vi-VN", "sourceQueryCulture": "en-US", "defaultPowerBIDataSourceVersion": "powerBI_V3",
            "tables": tables, "relationships": relationships,
            "expressions": [{"name": "pDataFolder", "kind": "m", "expression":
                             f'"{folder}" meta [IsParameterQuery=true, Type="Text", IsParameterQueryRequired=true]'}],
            "annotations": [
                {"name": "__PBI_TimeIntelligenceEnabled", "value": "0"},
                {"name": "PBI_QueryOrder", "value": json.dumps(["pDataFolder", *(item["name"] for item in tables)])},
            ],
        },
    }


def projection(entity, field, label=None, kind="Column", active=False):
    value = {
        "field": {kind: {"Expression": {"SourceRef": {"Entity": entity}}, "Property": field}},
        "queryRef": f"{entity}.{field}", "nativeQueryRef": field,
    }
    if label:
        value["displayName"] = label
    if active:
        value["active"] = True
    return value


def literal(value):
    return {"expr": {"Literal": {"Value": value}}}


def visual(kind, title=None, roles=None, objects=None, sort=None):
    content = {"visualType": kind, "drillFilterOtherVisuals": True}
    if roles:
        content["query"] = {"queryState": {role: {"projections": fields} for role, fields in roles.items()}}
    if sort:
        field, direction = sort
        content["query"]["sortDefinition"] = {"sort": [{"field": field["field"], "direction": direction}]}
    if title:
        content["visualContainerObjects"] = {"title": [{"properties": {
            "show": literal("true"), "text": literal("'" + title.replace("'", "''") + "'"),
        }}]}
    if objects:
        content["objects"] = objects
    return content


def textbox(lines):
    paragraphs = [{"textRuns": [{"value": text, "textStyle": {"fontFamily": "Segoe UI", "fontSize": f"{size}pt", "color": color}}]}
                  for text, size, color in lines]
    return visual("textbox", objects={"general": [{"properties": {"paragraphs": paragraphs}}]})


def slicer(entity, field, label, *, selected=None):
    config = {
        "data": [{"properties": {"mode": literal("'Dropdown'")}}],
        "header": [{"properties": {"show": literal("true"), "text": literal(f"'{label}'")}}],
    }
    if selected is not None:
        selected_filter = {
            "Version": 2, "From": [{"Name": "dim", "Entity": entity, "Type": 0}],
            "Where": [{"Condition": {"In": {
                "Expressions": [{"Column": {"Expression": {"SourceRef": {"Source": "dim"}}, "Property": field}}],
                "Values": [[{"Literal": {"Value": f"'{selected}'"}}]],
            }}}],
        }
        config["general"] = [{"properties": {"filter": {"filter": selected_filter}}}]
        config["selection"] = [{"properties": {"singleSelect": literal("true")}}]
    return visual("slicer", roles={"Values": [projection(entity, field, active=True)]}, objects=config)


def grid(title, fields):
    return visual("tableEx", title, {"Values": fields})


def bar(title, category, metric, legend=None, sort_by_category=False):
    roles = {"Category": [category], "Y": [metric]}
    if legend:
        roles["Series"] = [legend]
    order = (category, "Ascending") if sort_by_category else (metric, "Descending")
    color = {"solid": {"color": literal(f"'{TEAL}'")}}
    return visual("clusteredBarChart", title, roles, objects={"dataPoint": [{"properties": {"defaultColor": color}}]}, sort=order)


def cards(fields):
    return visual("cardVisual", roles={"Data": fields})


def report_pages():
    source = projection("DimSource", "source_label", "Nguồn")
    district = projection("DimDistrict", "district", "Khu vực")
    model = projection("DimModel", "model_label", "Phương pháp")
    price_band = projection("DimPriceBand", "price_band", "Nhóm giá")
    n_train, median_area, median_price, median_m2 = [
        projection("FactTrain", name, kind="Measure") for name in
        ("Số tin train", "Diện tích trung vị (m²)", "Giá trung vị (đ/tháng)", "Giá/m² trung vị (đ/m²/tháng)")
    ]
    n_test, n_groups, mae, rmse, r2, bias, reduction, small_sample = [
        projection("FactTest", name, kind="Measure") for name in
        ("Số tin test", "Số nhóm test", "MAE (đ/tháng)", "RMSE (đ/tháng)", "R²", "Phần dư TB (đ/tháng)",
         "Giảm MAE so với mốc", "Cỡ mẫu")
    ]
    source_filter = slicer("DimSource", "source_label", "Nguồn")
    district_filter = slicer("DimDistrict", "district", "Khu vực")
    return [
        ("gia_theo_khu_vuc", "Giá theo khu vực", [
            ((40, 24, 1280, 92), textbox([
                ("Giá thuê rao theo khu vực", 26, INK),
                ("Tập train · Kaggle 2015–2022 · Phongtro123 2025–2026 · DS111-W02-v1", 12, MUTED),
            ])),
            ((40, 129, 230, 80), source_filter), ((290, 129, 270, 80), district_filter),
            ((780, 124, 540, 99), cards([n_train, median_price])),
            ((40, 236, 580, 489), bar("Giá tháng trung vị theo khu vực và nguồn", district, median_price, source)),
            ((640, 236, 680, 489), grid("Bảng giá theo khu vực · tập train", [source, district, n_train, median_area, median_price, median_m2])),
        ]),
        ("so_sanh_mo_hinh", "So sánh mô hình", [
            ((40, 24, 1280, 92), textbox([
                ("So sánh mô hình dự đoán giá thuê", 26, INK),
                ("Tập test giữ riêng · Random Forest được chọn bằng kiểm định chéo ở tuần 5", 12, MUTED),
            ])),
            ((40, 129, 230, 80), source_filter), ((290, 129, 270, 80), district_filter),
            ((780, 124, 540, 99), cards([n_test, n_groups])),
            ((40, 236, 1280, 185), grid("Điểm test theo mô hình", [model, n_test, n_groups, mae, rmse, r2, bias, reduction])),
            ((40, 439, 1280, 286), bar("MAE trên cùng tập test · thấp hơn là tốt hơn", model, mae)),
        ]),
        ("sai_so_theo_nhom", "Sai số theo nhóm", [
            ((40, 24, 1280, 92), textbox([
                ("Sai số theo nhóm tin", 26, INK),
                ("Tập test · Phần dư dương nghĩa là mô hình dự đoán thấp hơn giá rao", 12, MUTED),
            ])),
            ((40, 129, 280, 80), slicer("DimModel", "model_label", "Phương pháp", selected="Random Forest")),
            ((340, 129, 250, 80), source_filter), ((610, 129, 310, 80), district_filter),
            ((940, 129, 380, 80), slicer("DimPriceBand", "price_band", "Nhóm giá")),
            ((40, 227, 610, 245), bar("MAE theo nhóm giá", price_band, mae, sort_by_category=True)),
            ((40, 489, 610, 236), grid("Sai số theo nguồn", [source, n_test, n_groups, mae, bias, small_sample])),
            ((668, 227, 652, 228), grid("Sai số theo nhóm giá rao", [price_band, n_test, n_groups, mae, bias, small_sample])),
            ((668, 472, 652, 253), grid("Sai số theo khu vực", [district, n_test, n_groups, mae, bias, small_sample])),
        ]),
    ]


def build_project(output_dir, data_folder):
    report = output_dir / f"{NAME}.Report"
    model = output_dir / f"{NAME}.SemanticModel"
    entry = output_dir / f"{NAME}.pbip"
    if any(path.exists() for path in (report, model, entry)):
        raise FileExistsError("Choose an empty destination or a destination without a DS111_TongKet project.")
    for filename in ("train_eda.csv", "test_predictions.csv"):
        if not (data_folder / filename).is_file():
            raise FileNotFoundError(data_folder / filename)

    write_json(model / "definition.pbism", {
        "$schema": SCHEMA + "item/semanticModel/definitionProperties/1.0.0/schema.json", "version": "1.0",
    })
    write_json(model / "model.bim", semantic_model(data_folder))
    write_json(report / "definition.pbir", {
        "$schema": SCHEMA + "item/report/definitionProperties/2.0.0/schema.json", "version": "4.0",
        "datasetReference": {"byPath": {"path": f"../{model.name}"}},
    })
    definition = report / "definition"
    write_json(definition / "version.json", {"$schema": REPORT_SCHEMA + "versionMetadata/1.0.0/schema.json", "version": "2.0.0"})
    write_json(definition / "report.json", {"$schema": REPORT_SCHEMA + "report/3.0.0/schema.json", "themeCollection": {}})
    pages = report_pages()
    page_names = [page[0] for page in pages]
    write_json(definition / "pages/pages.json", {
        "$schema": REPORT_SCHEMA + "pagesMetadata/1.0.0/schema.json", "pageOrder": page_names, "activePageName": page_names[0],
    })
    for page_name, label, visuals in pages:
        page = definition / "pages" / page_name
        write_json(page / "page.json", {
            "$schema": REPORT_SCHEMA + "page/2.0.0/schema.json", "name": page_name, "displayName": label,
            "displayOption": "FitToPage", "height": 768, "width": 1360,
        })
        for rank, ((x, y, width, height), properties) in enumerate(visuals, start=1):
            identifier = f"{page_name}_{rank:02d}"
            write_json(page / "visuals" / identifier / "visual.json", {
                "$schema": REPORT_SCHEMA + "visualContainer/2.7.0/schema.json", "name": identifier,
                "position": {"x": x, "y": y, "z": rank, "width": width, "height": height, "tabOrder": rank},
                "visual": properties,
            })
    write_json(entry, {
        "$schema": SCHEMA + "pbip/pbipProperties/1.0.0/schema.json", "version": "1.0",
        "artifacts": [{"report": {"path": report.name}}], "settings": {"enableAutoRecovery": True},
    })
    return entry


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-folder", type=Path, default=ROOT / "data/processed/powerbi")
    parser.add_argument("--output-dir", type=Path, default=ROOT / "reports")
    args = parser.parse_args()
    print(build_project(args.output_dir.resolve(), args.data_folder.resolve()))


if __name__ == "__main__":
    main()
