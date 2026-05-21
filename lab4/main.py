import json
from reader.csv_reader import CsvReader
from strategies.console_strategy import ConsoleStrategy
from strategies.file_strategy import FileStrategy
from strategies.redis_strategy import RedisStrategy
from strategies.kafka_strategy import KafkaStrategy


def main():
    with open("config.json") as f:
        config = json.load(f)

    reader = CsvReader()
    data = reader.read("data.csv")

    strategy_type = config["strategy"]

    if strategy_type == "console":
        strategy = ConsoleStrategy()

    elif strategy_type == "file":
        strategy = FileStrategy()

    elif strategy_type == "redis":
        strategy = RedisStrategy(config["redis"])
    elif strategy_type == "kafka":
        bootstrap_servers = config.get("kafka_servers", "localhost:9092")
        topic = config.get("kafka_topic", "lab4_topic")
        strategy = KafkaStrategy(bootstrap_servers, topic)
    else:
        raise Exception("Unknown strategy")

    strategy.output(data)


if __name__ == "__main__":
    main()
