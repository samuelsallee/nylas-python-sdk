# TeamsForBusinessDetails

An object that contains Microsoft Teams for Enterprise conferencing details.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**url** | **str** | The URL for the Microsoft Teams for Enterprise conference. | 

## Example

```python
from nylas_python_sdk.models.teams_for_business_details import TeamsForBusinessDetails

# TODO update the JSON string below
json = "{}"
# create an instance of TeamsForBusinessDetails from a JSON string
teams_for_business_details_instance = TeamsForBusinessDetails.from_json(json)
# print the JSON string representation of the object
print(TeamsForBusinessDetails.to_json())

# convert the object into a dict
teams_for_business_details_dict = teams_for_business_details_instance.to_dict()
# create an instance of TeamsForBusinessDetails from a dict
teams_for_business_details_from_dict = TeamsForBusinessDetails.from_dict(teams_for_business_details_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


