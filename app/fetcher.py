from elasticsearch import helpers, Elasticsearch
from proccessor import Processor
import csv

es = Elasticsearch("http://localhost:9200")

class ElasticSearchConfigurations:
    def __init__(self, index_name):
        self.index_name = index_name
        self.es = Elasticsearch("http://localhost:9200")


    def mapping_definition(self, parm_dict):
        body = {
            "mappings": {
                "properties": {}
            }
        }
        for field, f_type in parm_dict.items():
            body["mappings"]["properties"][field] = {"type": f_type}
        if es.indices.exists(index=self.index_name):
            es.indices.delete(index=self.index_name)
        es.indices.create(index=self.index_name, body=body)

    def load_from_csv(self, file_path):
        actions = []
        with open(file_path, newline='', encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                actions.append({
                    "_index": self.index_name,
                    "_source": row
                })
        if actions:
            helpers.bulk(self.es, actions)

    def function_applying(self, function, new_field_name, text_field):
        new_field = {
            "properties": {
                "processed_text": {"type": "keyword"}
            }
        }
        es.indices.put_mapping(index=self.index_name, body=new_field)
        docs = helpers.scan(
            client=self.es,
            index=self.index_name,
            query={"query": {"match_all": {}}}
        )
        actions = []
        for doc in docs:
            doc_id = doc["_id"]
            text = doc["_source"].get(text_field, "")
            processed_value = function(text)

            actions.append({
                "_op_type": "update",
                "_index": self.index_name,
                "_id": doc_id,
                "doc": {"processed_text": processed_value}
            })
        helpers.bulk(es, actions)

a = ElasticSearchConfigurations('test_index')
a.load_from_csv("../data/tweets_injected 3.csv")
a.function_applying(Processor.text_sentiment, "sentiment", "text")
