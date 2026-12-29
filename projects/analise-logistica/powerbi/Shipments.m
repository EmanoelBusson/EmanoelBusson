let
    Source = Csv.Document(File.Contents(BasePath & "/data/shipments.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    Headers = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    EmptyDates = Table.ReplaceValue(Headers,"",null,Replacer.ReplaceValue,{"delivered_date"}),
    Typed = Table.TransformColumnTypes(EmptyDates, {{"order_id", type text},{"order_date", type date},{"promised_date", type date},{"delivered_date", type date},{"region", type text},{"carrier", type text},{"status", type text},{"ordered_qty", Int64.Type},{"delivered_qty", Int64.Type},{"freight_cents", Int64.Type}}, "en-US")
in
    Typed
