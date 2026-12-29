let
    Source = Csv.Document(File.Contents(BasePath & "/data/items.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    Headers = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Typed = Table.TransformColumnTypes(Headers, {{"item_id", Int64.Type},{"order_id", Int64.Type},{"product_id", Int64.Type},{"quantity", Int64.Type},{"unit_price_cents", Int64.Type}}, "en-US")
in
    Typed
