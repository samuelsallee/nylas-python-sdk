# Detail

Delivery details reported by the recipient's mail server. Only the fields that apply to the event are included.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**smtp_response** | **str** | The SMTP response from the recipient&#39;s mail server. | [optional] 
**processing_time_ms** | **int** | How long delivery took, in milliseconds. | [optional] 
**reporting_mta** | **str** | The mail server that reported the event. | [optional] 
**remote_mta_ip** | **str** | The IP address of the recipient&#39;s mail server. | [optional] 
**bounce_type** | **str** | The bounce type, such as &#x60;Permanent&#x60; or &#x60;Transient&#x60;. | [optional] 
**bounce_subtype** | **str** | The bounce subtype, such as &#x60;General&#x60;, &#x60;NoEmail&#x60;, &#x60;MailboxFull&#x60;, or &#x60;Suppressed&#x60;. &#x60;Suppressed&#x60; means the address is on a suppression list because of an earlier bounce or complaint. | [optional] 
**status** | **str** | The enhanced SMTP status code. | [optional] 
**action** | **str** | The delivery action the mail server reported. | [optional] 
**diagnostic_code** | **str** | The diagnostic message from the recipient&#39;s mail server. | [optional] 
**feedback_type** | **str** | For a complaint, the type of feedback the mailbox provider reported, such as &#x60;abuse&#x60;. | [optional] 
**complaint_subtype** | **str** | For a complaint, the complaint subtype, if the provider reported one. | [optional] 

## Example

```python
from nylas_python_sdk.models.detail import Detail

# TODO update the JSON string below
json = "{}"
# create an instance of Detail from a JSON string
detail_instance = Detail.from_json(json)
# print the JSON string representation of the object
print(Detail.to_json())

# convert the object into a dict
detail_dict = detail_instance.to_dict()
# create an instance of Detail from a dict
detail_from_dict = Detail.from_dict(detail_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


