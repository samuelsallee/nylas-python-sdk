# SendFinding

A likely cause of a problem with your sending, and what to do about it.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**rule** | **str** | The kind of finding. &#x60;concentration&#x60; means most of the problem comes from one sending domain, sender, or recipient domain. &#x60;spike&#x60; means one day was much worse than usual. &#x60;overall&#x60; means the problem is spread across your sending. | [optional] 
**severity** | **str** | &#x60;high&#x60; when the rate is past the critical line, &#x60;watch&#x60; when it&#39;s past the warning line. | [optional] 
**title** | **str** | A one-line summary of the finding. | [optional] 
**evidence** | [**SendFindingEvidence**](SendFindingEvidence.md) |  | [optional] 
**recommendation** | **str** | What to do next. | [optional] 
**logs_filter** | **Dict[str, object]** | Query parameters for [List send events](/docs/reference/api/send-events/list-send-events/) that return the events behind the finding. | [optional] 

## Example

```python
from nylas_python_sdk.models.send_finding import SendFinding

# TODO update the JSON string below
json = "{}"
# create an instance of SendFinding from a JSON string
send_finding_instance = SendFinding.from_json(json)
# print the JSON string representation of the object
print(SendFinding.to_json())

# convert the object into a dict
send_finding_dict = send_finding_instance.to_dict()
# create an instance of SendFinding from a dict
send_finding_from_dict = SendFinding.from_dict(send_finding_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


