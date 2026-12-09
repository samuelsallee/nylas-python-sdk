# SkypeForBusinessDetails

An object that contains Skype for Business conferencing details.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**url** | **str** | The URL for the Skype for Business conference. | 

## Example

```python
from nylas_python_sdk.models.skype_for_business_details import SkypeForBusinessDetails

# TODO update the JSON string below
json = "{}"
# create an instance of SkypeForBusinessDetails from a JSON string
skype_for_business_details_instance = SkypeForBusinessDetails.from_json(json)
# print the JSON string representation of the object
print(SkypeForBusinessDetails.to_json())

# convert the object into a dict
skype_for_business_details_dict = skype_for_business_details_instance.to_dict()
# create an instance of SkypeForBusinessDetails from a dict
skype_for_business_details_from_dict = SkypeForBusinessDetails.from_dict(skype_for_business_details_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


