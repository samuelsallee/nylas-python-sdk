# CreateFolder


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | Creates a folder with the specified display name. Agent Accounts accept names up to 2,048 bytes (UTF-8 encoded). | 
**parent_id** | **str** | (Microsoft and EWS only) The ID of the parent folder. | [optional] 
**text_color** | **str** | (Google only) The text color of the folder, in hexadecimal format (for example, &#x60;#0099EE&#x60;). See the [list of Google-defined values](https://developers.google.com/gmail/api/reference/rest/v1/users.labels#color) for more information. | [optional] 
**background_color** | **str** | (Google only) The background color of the folder, in hexadecimal format (for example, &#x60;#0099EE&#x60;). See the [list of Google-defined values](https://developers.google.com/gmail/api/reference/rest/v1/users.labels#color) for more information. | [optional] 

## Example

```python
from nylas_python_sdk.models.create_folder import CreateFolder

# TODO update the JSON string below
json = "{}"
# create an instance of CreateFolder from a JSON string
create_folder_instance = CreateFolder.from_json(json)
# print the JSON string representation of the object
print(CreateFolder.to_json())

# convert the object into a dict
create_folder_dict = create_folder_instance.to_dict()
# create an instance of CreateFolder from a dict
create_folder_from_dict = CreateFolder.from_dict(create_folder_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


