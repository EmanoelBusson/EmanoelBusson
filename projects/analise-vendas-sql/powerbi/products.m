let
    Source = Csv.Document(File.Contents(BasePath & "/data/products.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    Headers = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Typed = Table.TransformColumnTypes(Headers, {{"product_id", Int64.Type},{"product_name", type text},{"category", type text}}, "en-US")
in
    Typed
