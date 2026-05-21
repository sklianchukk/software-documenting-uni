import json
from kafka import KafkaProducer
from strategies.output_strategy import OutputStrategy


class KafkaStrategy(OutputStrategy):
    def __init__(self, bootstrap_servers, topic):
        # initialize kafka producer with serialization logic
        # value_serializer ensures dicts are converted to json bytes automatically
        self.topic = topic
        self.producer = KafkaProducer(
            bootstrap_servers=bootstrap_servers,
            value_serializer=lambda v: json.dumps(v).encode("utf-8"),
        )

    def output(self, data):
        # iterate through the dataset and push each record as a separate message
        for record in data:
            self.producer.send(self.topic, record)

        # force transmission of all buffered messages before finishing execution
        self.producer.flush()
        self.producer.close()
