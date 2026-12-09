# UpdateFolder


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | The name of the folder to be updated. | [optional] 
**parent_id** | **str** | (Microsoft and EWS only) The ID of the parent folder. | [optional] 
**text_color** | **str** | (Google only) The text color of the folder, in hexadecimal format (for example, &#x60;#0099EE&#x60;). See [Google&#39;s reference documentation](https://developers.google.com/gmail/api/reference/rest/v1/users.labels#color) for a list of accepted values. | [optional] 
**background_color** | **str** | (Google only) The background color of the folder, in hexadecimal format (for example, &#x60;#0099EE&#x60;). See [Google&#39;s reference documentation](https://developers.google.com/gmail/api/reference/rest/v1/users.labels#color) for a list of accepted values. | [optional] 

## Example

```python
from nylas_python_sdk.models.update_folder import UpdateFolder

# TODO update the JSON string below
json = "{}"
# create an instance of UpdateFolder from a JSON string
update_folder_instance = UpdateFolder.from_json(json)
# print the JSON string representation of the object
print(UpdateFolder.to_json())

# convert the object into a dict
update_folder_dict = update_folder_instance.to_dict()
# create an instance of UpdateFolder from a dict
update_folder_from_dict = UpdateFolder.from_dict(update_folder_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


