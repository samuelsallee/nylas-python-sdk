# ContactWebPage


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**url** | **str** | A URL that links to the contact&#39;s website. | 
**type** | **str** | The website type. | [optional] 

## Example

```python
from nylas_python_sdk.models.contact_web_page import ContactWebPage

# TODO update the JSON string below
json = "{}"
# create an instance of ContactWebPage from a JSON string
contact_web_page_instance = ContactWebPage.from_json(json)
# print the JSON string representation of the object
print(ContactWebPage.to_json())

# convert the object into a dict
contact_web_page_dict = contact_web_page_instance.to_dict()
# create an instance of ContactWebPage from a dict
contact_web_page_from_dict = ContactWebPage.from_dict(contact_web_page_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


