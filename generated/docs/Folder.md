# Folder

An email folder or label.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**background_color** | **str** | (Google only) The background color of the folder, in hexadecimal format (for example, &#x60;#0099EE&#x60;). See the [list of Google-defined values](https://developers.google.com/gmail/api/reference/rest/v1/users.labels#color) for more information. | [optional] 
**child_count** | **int** | (Microsoft and EWS only) The number of immediate child folders nested under the specified folder. | [optional] [readonly] 
**grant_id** | **str** | The ID of grant for the connected user. | [optional] [readonly] 
**id** | **str** | A globally unique object identifier for Microsoft accounts. An email address for Google accounts. | [optional] 
**name** | **str** | The name of the folder. | [optional] 
**object** | **str** | The type of object. | [optional] 
**parent_id** | **str** | (Microsoft and EWS only) The ID of the parent folder. | [optional] 
**system_folder** | **bool** | (Google only) If &#x60;true&#x60;, the folder is a standard folder created by Google. If &#x60;false&#x60;, the folder was created by the user. | [optional] [readonly] 
**text_color** | **str** | (Google only) The text color of the folder, in hexadecimal format (for example, &#x60;#0099EE&#x60;). See the [list of Google-defined values](https://developers.google.com/gmail/api/reference/rest/v1/users.labels#color) for more information. | [optional] 
**total_count** | **int** | The number of items inside the folder. | [optional] [readonly] 
**unread_count** | **int** | The number of unread items inside the folder. | [optional] [readonly] 
**attributes** | **List[str]** | An array of attribute descriptors shared by system folders across providers. For example, folders that contain sent messages (\&quot;Sent Items\&quot; on Microsoft, or \&quot;SENT\&quot; on other providers) have the &#x60;[\&quot;\\\\Sent\&quot;]&#x60; attribute. For more information, see [Common folder attributes](/docs/v3/email/folders/#common-folder-attributes). If a folder does not have one of the standard system folders, Nylas returns the &#x60;attributes&#x60; array empty.  You can&#39;t query for folders using attributes, but you _can_ manually filter through folders to find any that match the attributes you&#39;re looking for. | [optional] 

## Example

```python
from nylas_python_sdk.models.folder import Folder

# TODO update the JSON string below
json = "{}"
# create an instance of Folder from a JSON string
folder_instance = Folder.from_json(json)
# print the JSON string representation of the object
print(Folder.to_json())

# convert the object into a dict
folder_dict = folder_instance.to_dict()
# create an instance of Folder from a dict
folder_from_dict = Folder.from_dict(folder_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


