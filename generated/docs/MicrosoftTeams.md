# MicrosoftTeams

Manually attach Microsoft Teams details to the event.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**provider** | **str** | The conferencing provider for the event. | [optional] 
**details** | [**MicrosoftTeamsDetails**](MicrosoftTeamsDetails.md) |  | 

## Example

```python
from nylas_python_sdk.models.microsoft_teams import MicrosoftTeams

# TODO update the JSON string below
json = "{}"
# create an instance of MicrosoftTeams from a JSON string
microsoft_teams_instance = MicrosoftTeams.from_json(json)
# print the JSON string representation of the object
print(MicrosoftTeams.to_json())

# convert the object into a dict
microsoft_teams_dict = microsoft_teams_instance.to_dict()
# create an instance of MicrosoftTeams from a dict
microsoft_teams_from_dict = MicrosoftTeams.from_dict(microsoft_teams_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


