# TransactionalSendMessageTemplate

The template from your request. Returned when the request includes `template`.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | The template ID. | [optional] 
**strict** | **bool** | When &#x60;true&#x60;, Nylas returns an error if the template contains variables that aren&#39;t defined in the &#x60;variables&#x60; object. | [optional] 
**variables** | **Dict[str, object]** | The variables from your request. | [optional] 

## Example

```python
from nylas_python_sdk.models.transactional_send_message_template import TransactionalSendMessageTemplate

# TODO update the JSON string below
json = "{}"
# create an instance of TransactionalSendMessageTemplate from a JSON string
transactional_send_message_template_instance = TransactionalSendMessageTemplate.from_json(json)
# print the JSON string representation of the object
print(TransactionalSendMessageTemplate.to_json())

# convert the object into a dict
transactional_send_message_template_dict = transactional_send_message_template_instance.to_dict()
# create an instance of TransactionalSendMessageTemplate from a dict
transactional_send_message_template_from_dict = TransactionalSendMessageTemplate.from_dict(transactional_send_message_template_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


