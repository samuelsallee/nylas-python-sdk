# TeamsForBusiness

Manually attach Teams for Business details to the event.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**provider** | **str** | The conferencing provider for the event. | [optional] 
**details** | [**TeamsForBusinessDetails**](TeamsForBusinessDetails.md) |  | 

## Example

```python
from nylas_python_sdk.models.teams_for_business import TeamsForBusiness

# TODO update the JSON string below
json = "{}"
# create an instance of TeamsForBusiness from a JSON string
teams_for_business_instance = TeamsForBusiness.from_json(json)
# print the JSON string representation of the object
print(TeamsForBusiness.to_json())

# convert the object into a dict
teams_for_business_dict = teams_for_business_instance.to_dict()
# create an instance of TeamsForBusiness from a dict
teams_for_business_from_dict = TeamsForBusiness.from_dict(teams_for_business_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


