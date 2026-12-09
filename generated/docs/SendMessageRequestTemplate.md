# SendMessageRequestTemplate

The [template](/docs/reference/api/application-level-templates/) to use for the message. Can be overriden by the `body` and `subject` fields.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | The template ID. | [optional] 
**strict** | **bool** | When &#x60;true&#x60;, Nylas returns an error if the template contains variables that aren&#39;t defined in the &#x60;variables&#x60; object. | [optional] [default to True]
**variables** | **Dict[str, object]** | A set of key/value pairs representing variables to substitute for values in the template. | [optional] 

## Example

```python
from nylas_python_sdk.models.send_message_request_template import SendMessageRequestTemplate

# TODO update the JSON string below
json = "{}"
# create an instance of SendMessageRequestTemplate from a JSON string
send_message_request_template_instance = SendMessageRequestTemplate.from_json(json)
# print the JSON string representation of the object
print(SendMessageRequestTemplate.to_json())

# convert the object into a dict
send_message_request_template_dict = send_message_request_template_instance.to_dict()
# create an instance of SendMessageRequestTemplate from a dict
send_message_request_template_from_dict = SendMessageRequestTemplate.from_dict(send_message_request_template_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


