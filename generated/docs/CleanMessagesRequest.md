# CleanMessagesRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**message_id** | **List[str]** | An array of IDs for the messages Nylas will clean. | 
**ignore_links** | **bool** | If &#x60;true&#x60;, removes link-related tags (&#x60;&lt;a&gt;&#x60;) from the message while keeping the text. | [optional] [default to True]
**ignore_images** | **bool** | If &#x60;true&#x60;, removes images from the message. | [optional] [default to True]
**images_as_markdown** | **bool** | If &#x60;true&#x60;, converts images in the message to [Markdown](https://en.wikipedia.org/wiki/Markdown). Can&#39;t be &#x60;false&#x60; when &#x60;html_as_markdown&#x60; is &#x60;true&#x60;.  For Agent Accounts, the default is &#x60;false&#x60;. Set &#x60;images_as_markdown&#x60; to &#x60;true&#x60; when you set &#x60;html_as_markdown&#x60; to &#x60;true&#x60; for an Agent Account. | [optional] [default to True]
**ignore_tables** | **bool** | If &#x60;true&#x60;, removes table-related tags (&#x60;&lt;table&gt;&#x60;, &#x60;&lt;th&gt;&#x60;, &#x60;&lt;td&gt;&#x60;, &#x60;&lt;tr&gt;&#x60;) from the message while keeping rows. | [optional] [default to True]
**remove_conclusion_phrases** | **bool** | If &#x60;true&#x60;, removes phrases such as \&quot;Best\&quot; and \&quot;Regards\&quot; from the message signature. | [optional] [default to True]
**html_as_markdown** | **bool** | **This property is in beta**. If &#x60;true&#x60;, converts the message to [Markdown](https://en.wikipedia.org/wiki/Markdown). Can&#39;t be &#x60;true&#x60; when &#x60;images_as_markdown&#x60; is &#x60;false&#x60;. | [optional] [default to False]

## Example

```python
from nylas_python_sdk.models.clean_messages_request import CleanMessagesRequest

# TODO update the JSON string below
json = "{}"
# create an instance of CleanMessagesRequest from a JSON string
clean_messages_request_instance = CleanMessagesRequest.from_json(json)
# print the JSON string representation of the object
print(CleanMessagesRequest.to_json())

# convert the object into a dict
clean_messages_request_dict = clean_messages_request_instance.to_dict()
# create an instance of CleanMessagesRequest from a dict
clean_messages_request_from_dict = CleanMessagesRequest.from_dict(clean_messages_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


