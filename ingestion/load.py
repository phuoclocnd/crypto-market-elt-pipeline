import dlt

from ingestion.extract import coingecko_source


def run() -> None:
    pipeline = dlt.pipeline(
        pipeline_name="rest_api_coingecko",
        destination="filesystem",
        dataset_name="bronze",
    )
    source = coingecko_source(api_key=dlt.secrets["sources.extract.api_key"])
    print(pipeline.run(source, loader_file_format="parquet"))


if __name__ == "__main__":
    run()