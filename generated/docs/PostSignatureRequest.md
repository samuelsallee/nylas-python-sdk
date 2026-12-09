# PostSignatureRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | A label for the signature (for example, \&quot;Work\&quot;, \&quot;Personal\&quot;, or \&quot;Mobile\&quot;). | 
**body** | **str** | The HTML content of the signature. Maximum 100 KB. Nylas stores the HTML as you send it. | 

## Example

```python
from nylas_python_sdk.models.post_signature_request import PostSignatureRequest

# TODO update the JSON string below
json = "{}"
# create an instance of PostSignatureRequest from a JSON string
post_signature_request_instance = PostSignatureRequest.from_json(json)
# print the JSON string representation of the object
print(PostSignatureRequest.to_json())

# convert the object into a dict
post_signature_request_dict = post_signature_request_instance.to_dict()
# create an instance of PostSignatureRequest from a dict
post_signature_request_from_dict = PostSignatureRequest.from_dict(post_signature_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


