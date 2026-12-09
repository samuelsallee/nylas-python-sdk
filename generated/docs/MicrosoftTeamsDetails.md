# MicrosoftTeamsDetails

An object that contains Microsoft Teams conferencing details.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**url** | **str** | The URL for the Microsoft Teams conference. | 

## Example

```python
from nylas_python_sdk.models.microsoft_teams_details import MicrosoftTeamsDetails

# TODO update the JSON string below
json = "{}"
# create an instance of MicrosoftTeamsDetails from a JSON string
microsoft_teams_details_instance = MicrosoftTeamsDetails.from_json(json)
# print the JSON string representation of the object
print(MicrosoftTeamsDetails.to_json())

# convert the object into a dict
microsoft_teams_details_dict = microsoft_teams_details_instance.to_dict()
# create an instance of MicrosoftTeamsDetails from a dict
microsoft_teams_details_from_dict = MicrosoftTeamsDetails.from_dict(microsoft_teams_details_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


