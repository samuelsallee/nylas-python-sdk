import unittest
from copy import deepcopy

from normalize_spec import normalize


def schema():
    return {"title": "data", "type": "object", "properties": {
        "error": {"type": "object", "properties": {"message": {"type": "string"}}}
    }}


class NormalizeTest(unittest.TestCase):
    def test_unique_response_and_component_names(self):
        doc = {"openapi": "3.1.0", "components": {"schemas": {
            "ErrorA": schema(), "ErrorB": schema()}}, "paths": {
            "/example": {"get": {"operationId": "getExample", "responses": {
                code: {"content": {"application/json": {"schema": schema()}}}
                for code in ("400", "401")
            }}}
        }}
        before = deepcopy(doc)
        result = normalize(doc)
        self.assertEqual(doc, before)
        self.assertEqual(result, normalize(doc))
        responses = result["paths"]["/example"]["get"]["responses"]
        models = [response["content"]["application/json"]["schema"] for response in responses.values()]
        models.extend(result["components"]["schemas"].values())
        titles = [name for model in models
                  for name in (model["title"], model["properties"]["error"]["title"])]
        self.assertEqual(len(titles), len(set(titles)))
        for model in models:
            self.assertEqual(model["properties"]["error"]["properties"]["message"], {"type": "string"})

    def test_references_unchanged(self):
        ref = {"$ref": "#/components/schemas/Foo"}
        doc = {"components": {"schemas": {"Foo": schema(), "Alias": ref}}}
        self.assertEqual(normalize(doc)["components"]["schemas"]["Alias"], ref)


if __name__ == "__main__":
    unittest.main()
