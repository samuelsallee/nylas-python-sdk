# ListSendAlertRules200Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The request ID. | [optional] 
**data** | [**List[AlertRule]**](AlertRule.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.list_send_alert_rules200_response import ListSendAlertRules200Response

# TODO update the JSON string below
json = "{}"
# create an instance of ListSendAlertRules200Response from a JSON string
list_send_alert_rules200_response_instance = ListSendAlertRules200Response.from_json(json)
# print the JSON string representation of the object
print(ListSendAlertRules200Response.to_json())

# convert the object into a dict
list_send_alert_rules200_response_dict = list_send_alert_rules200_response_instance.to_dict()
# create an instance of ListSendAlertRules200Response from a dict
list_send_alert_rules200_response_from_dict = ListSendAlertRules200Response.from_dict(list_send_alert_rules200_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


