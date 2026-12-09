# SendFindingEvidence

The numbers behind the finding.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**metric** | **str** | The rate the finding is about. | [optional] 
**value** | **float** | The rate for the subject of the finding, as a percentage. | [optional] 
**threshold** | **float** | The healthy limit for the rate, as a percentage. | [optional] 
**dimension** | **str** | For a &#x60;concentration&#x60; finding, what the subject is grouped by. Empty for other findings. | [optional] 
**dimension_value** | **str** | For a &#x60;concentration&#x60; finding, the sending domain, sender, or recipient domain the problem comes from. | [optional] 
**share_of_excess** | **float** | For a &#x60;concentration&#x60; finding, the share of the problem that comes from this subject, as a fraction from 0 to 1. | [optional] 
**day** | **date** | For a &#x60;spike&#x60; finding, the day of the spike. | [optional] 
**baseline_value** | **float** | For a &#x60;spike&#x60; finding, the usual rate over the previous 28 days, as a percentage. | [optional] 
**totals** | [**Counts**](Counts.md) |  | [optional] 
**window** | [**Window**](Window.md) |  | [optional] 

## Example

```python
from nylas_python_sdk.models.send_finding_evidence import SendFindingEvidence

# TODO update the JSON string below
json = "{}"
# create an instance of SendFindingEvidence from a JSON string
send_finding_evidence_instance = SendFindingEvidence.from_json(json)
# print the JSON string representation of the object
print(SendFindingEvidence.to_json())

# convert the object into a dict
send_finding_evidence_dict = send_finding_evidence_instance.to_dict()
# create an instance of SendFindingEvidence from a dict
send_finding_evidence_from_dict = SendFindingEvidence.from_dict(send_finding_evidence_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


