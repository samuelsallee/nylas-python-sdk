# UpdateDomain200ResponseData


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | The domain&#39;s new name. | [optional] 
**updated_at** | **float** | When the domain was updated, as a Unix timestamp in seconds. | [optional] 

## Example

```python
from nylas_python_sdk.models.update_domain200_response_data import UpdateDomain200ResponseData

# TODO update the JSON string below
json = "{}"
# create an instance of UpdateDomain200ResponseData from a JSON string
update_domain200_response_data_instance = UpdateDomain200ResponseData.from_json(json)
# print the JSON string representation of the object
print(UpdateDomain200ResponseData.to_json())

# convert the object into a dict
update_domain200_response_data_dict = update_domain200_response_data_instance.to_dict()
# create an instance of UpdateDomain200ResponseData from a dict
update_domain200_response_data_from_dict = UpdateDomain200ResponseData.from_dict(update_domain200_response_data_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


