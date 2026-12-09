# CreateSendAlertRule201Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** | The request ID. | [optional] 
**data** | [**AlertRule**](AlertRule.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.create_send_alert_rule201_response import CreateSendAlertRule201Response

# TODO update the JSON string below
json = "{}"
# create an instance of CreateSendAlertRule201Response from a JSON string
create_send_alert_rule201_response_instance = CreateSendAlertRule201Response.from_json(json)
# print the JSON string representation of the object
print(CreateSendAlertRule201Response.to_json())

# convert the object into a dict
create_send_alert_rule201_response_dict = create_send_alert_rule201_response_instance.to_dict()
# create an instance of CreateSendAlertRule201Response from a dict
create_send_alert_rule201_response_from_dict = CreateSendAlertRule201Response.from_dict(create_send_alert_rule201_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


