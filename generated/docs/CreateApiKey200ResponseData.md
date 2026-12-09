# CreateApiKey200ResponseData


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**api_key** | **str** | The API key. | [optional] 
**application_id** | **str** | The application ID associated with the API key. | [optional] 
**created_at** | **float** | When the API key was created, in seconds using the Unix timestamp format. | [optional] 
**expires_at** | **float** | When the API key will expire, in seconds using the Unix timestamp format. | [optional] 
**id** | **str** | The API key ID. | [optional] 
**name** | **str** | The name of the API key. | [optional] 
**permissions** | **List[str]** | The permissions assigned to the API key. Nylas always sets this to &#x60;[\&quot;all\&quot;]&#x60;. | [optional] 
**status** | **str** | The status of the API key. | [optional] 
**updated_at** | **float** | When the API key was last updated, in seconds using the Unix timestamp format. For new API keys, this value is the same as &#x60;created_at&#x60;. | [optional] 

## Example

```python
from nylas_python_sdk.models.create_api_key200_response_data import CreateApiKey200ResponseData

# TODO update the JSON string below
json = "{}"
# create an instance of CreateApiKey200ResponseData from a JSON string
create_api_key200_response_data_instance = CreateApiKey200ResponseData.from_json(json)
# print the JSON string representation of the object
print(CreateApiKey200ResponseData.to_json())

# convert the object into a dict
create_api_key200_response_data_dict = create_api_key200_response_data_instance.to_dict()
# create an instance of CreateApiKey200ResponseData from a dict
create_api_key200_response_data_from_dict = CreateApiKey200ResponseData.from_dict(create_api_key200_response_data_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


