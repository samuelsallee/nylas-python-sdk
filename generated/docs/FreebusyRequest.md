# FreebusyRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**start_time** | **int** | The start of a time block, in seconds using the Unix timestamp format. Nylas uses &#x60;start_time&#x60; and &#x60;end_time&#x60; to assess the specified account&#39;s free/busy schedule. | 
**end_time** | **int** | The end of a time block, in seconds using the Unix timestamp format. Nylas uses &#x60;start_time&#x60; and &#x60;end_time&#x60; to assess the specified account&#39;s free/busy schedule.  For Google and EWS accounts, Nylas can query a timespan of up to 3 months from the &#x60;start_time&#x60;.  For Microsoft Graph accounts, Nylas can query a timespan of up to 62 days from the &#x60;start_time&#x60;. | 
**emails** | **List[str]** | A list of email addresses to check the free/busy schedules for. | 
**tentative_as_busy** | **bool** | (Microsoft Graph only) When &#x60;true&#x60;, Nylas treats tentative events as busy. | [optional] [default to False]

## Example

```python
from nylas_python_sdk.models.freebusy_request import FreebusyRequest

# TODO update the JSON string below
json = "{}"
# create an instance of FreebusyRequest from a JSON string
freebusy_request_instance = FreebusyRequest.from_json(json)
# print the JSON string representation of the object
print(FreebusyRequest.to_json())

# convert the object into a dict
freebusy_request_dict = freebusy_request_instance.to_dict()
# create an instance of FreebusyRequest from a dict
freebusy_request_from_dict = FreebusyRequest.from_dict(freebusy_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


