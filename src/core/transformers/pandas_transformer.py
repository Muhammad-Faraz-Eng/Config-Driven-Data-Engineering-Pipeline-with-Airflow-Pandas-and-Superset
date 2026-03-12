from src.core.transformers.base_transformer import BaseTransformer


class PandasTransformer(BaseTransformer):
    def transform(self, df, transform_type=None):
        print("starting transformation")

        if transform_type == "dim_customers":
            df = df.drop_duplicates()
            df = df[
                [
                    "customer_id",
                    "customer_unique_id",
                    "customer_zip_code_prefix",
                    "customer_city",
                    "customer_state",
                ]
            ]

            df.columns = [
                "customer_id",
                "customer_unique_id",
                "zip_code_prefix",
                "city",
                "state",
            ]

            print(f"Rows after deduplication: {len(df)}")
            return df

        if transform_type == "dim_products":
            df = df.drop_duplicates(subset=["product_id"])

            df = df[
                [
                    "product_id",
                    "product_category_name",
                    "product_weight_g",
                ]
            ]

            return df

        if transform_type == "fact_orders":
            orders = df["orders"]
            items = df["items"]
            payments = df["payments"]
            reviews = df["reviews"]

            df = orders.merge(items, on="order_id")

            df = df.merge(payments, on="order_id", how="left")

            df = df.merge(reviews, on="order_id", how="left")

            fact = (
                df.groupby("order_id")
                .agg(
                    {
                        "customer_id": "first",
                        "order_purchase_timestamp": "first",
                        "order_status": "first",
                        "price": "sum",
                        "payment_value": "sum",
                        "review_score": "mean",
                        "order_item_id": "count",
                    }
                )
                .reset_index()
            )

            fact.columns = [
                "order_id",
                "customer_id",
                "order_purchase_timestamp",
                "order_status",
                "total_price",
                "payment_value",
                "review_score",
                "total_items",
            ]

            return fact

        if transform_type == "sales_mart":
            df["month"] = df["order_purchase_timestamp"].dt.to_period("M").astype(str)

            mart = df.groupby("month").agg({"total_price": "sum"}).reset_index()

            return mart

        if transform_type == "monthly_sales_mart":
            df["month"] = df["order_purchase_timestamp"].dt.to_period("M").astype(str)

            mart = (
                df.groupby("month")
                .agg({"total_price": "sum", "order_id": "count"})
                .reset_index()
            )

            mart.columns = ["month", "revenue", "orders"]

            return mart

        if transform_type == "category_sales_mart":
            items = df["items"]
            products = df["products"]

            df = items.merge(products, on="product_id")

            mart = (
                df.groupby("product_category_name").agg({"price": "sum"}).reset_index()
            )

            mart.columns = ["category", "sales"]

            return mart

        if transform_type == "state_revenue_mart":
            fact = df["fact"]
            customers = df["customers"]

            df = fact.merge(customers, on="customer_id")

            if "state" not in df.columns and "customer_state" in df.columns:
                df = df.rename(columns={"customer_state": "state"})

            mart = df.groupby("state").agg({"total_price": "sum"}).reset_index()

            mart.columns = ["state", "revenue"]

            return mart

        return df
