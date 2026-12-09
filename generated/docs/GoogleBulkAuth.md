# GoogleBulkAuth

Create a grant via a Google Service Account.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**provider** | **str** | The user&#39;s OAuth provider. | 
**settings** | [**GoogleBulkAuthSettings**](GoogleBulkAuthSettings.md) |  | 

## Example

```python
from nylas_python_sdk.models.google_bulk_auth import GoogleBulkAuth

# TODO update the JSON string below
json = "{}"
# create an instance of GoogleBulkAuth from a JSON string
google_bulk_auth_instance = GoogleBulkAuth.from_json(json)
# print the JSON string representation of the object
print(GoogleBulkAuth.to_json())

# convert the object into a dict
google_bulk_auth_dict = google_bulk_auth_instance.to_dict()
# create an instance of GoogleBulkAuth from a dict
google_bulk_auth_from_dict = GoogleBulkAuth.from_dict(google_bulk_auth_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


