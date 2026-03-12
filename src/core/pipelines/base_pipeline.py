class BasePipeline:
    def __init__(self, config, extractor, transformer, loader):
        self.config = config
        self.extractor = extractor
        self.transformer = transformer
        self.loader = loader

    def extract(self, watermark=None):
        if "source_tables" in self.config:
            return {
                key: self.extractor.extract(f"SELECT * FROM {table}")
                for key, table in self.config["source_tables"].items()
            }
        query = self._build_query(watermark)
        return self.extractor.extract(query)

    def transform(self, df):
        return self.transformer.transform(df, transform_type=self.config.get("transform_type"))

    def run(self):
        print(f"Starting Pipeline: {self.config['pipeline_name']}")

        raw_data = self.extract()

        transformed = self.transform(raw_data)

        self.loader.load(self.config["target_table"], transformed)

        print("Pipeline Finished ")

    def _build_query(self, watermark=None):
        table = self.config["source_table"]
        query = f"SELECT * FROM {table}"
        if watermark:
            col = self.config["incremental_column"]
            query += f" WHERE {col} > '{watermark}'"
        return query
