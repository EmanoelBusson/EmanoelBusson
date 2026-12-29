let
    Source = Csv.Document(File.Contents(BasePath & "/data/orders.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    Headers = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Typed = Table.TransformColumnTypes(Headers, {{"order_id", Int64.Type},{"order_date", type date},{"region", type text},{"channel", type text},{"status", type text}}, "en-US")
in
    Typed
