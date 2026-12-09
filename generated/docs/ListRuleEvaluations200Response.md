# ListRuleEvaluations200Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | ID of the request. | [optional] 
**data** | [**List[GrantRuleEvaluationObject]**](GrantRuleEvaluationObject.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.list_rule_evaluations200_response import ListRuleEvaluations200Response

# TODO update the JSON string below
json = "{}"
# create an instance of ListRuleEvaluations200Response from a JSON string
list_rule_evaluations200_response_instance = ListRuleEvaluations200Response.from_json(json)
# print the JSON string representation of the object
print(ListRuleEvaluations200Response.to_json())

# convert the object into a dict
list_rule_evaluations200_response_dict = list_rule_evaluations200_response_instance.to_dict()
# create an instance of ListRuleEvaluations200Response from a dict
list_rule_evaluations200_response_from_dict = ListRuleEvaluations200Response.from_dict(list_rule_evaluations200_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


