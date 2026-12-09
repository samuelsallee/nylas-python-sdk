# PutGrantSettingRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**synced_calendars** | **List[str]** | The calendar IDs to sync, from 1 to 50. Nylas syncs and sends &#x60;calendar.*&#x60; and &#x60;event.*&#x60; notifications for these calendars only, starting from the grant&#39;s next sync. It checks every ID against the grant&#39;s calendars before it saves anything, so use the provider&#39;s calendar IDs from [&#x60;GET /v3/grants/{grant_id}/calendars&#x60;](/docs/reference/api/calendar/get-all-calendars/), not &#x60;primary&#x60;. To remove the list, delete the setting instead of sending an empty array. | 

## Example

```python
from nylas_python_sdk.models.put_grant_setting_request import PutGrantSettingRequest

# TODO update the JSON string below
json = "{}"
# create an instance of PutGrantSettingRequest from a JSON string
put_grant_setting_request_instance = PutGrantSettingRequest.from_json(json)
# print the JSON string representation of the object
print(PutGrantSettingRequest.to_json())

# convert the object into a dict
put_grant_setting_request_dict = put_grant_setting_request_instance.to_dict()
# create an instance of PutGrantSettingRequest from a dict
put_grant_setting_request_from_dict = PutGrantSettingRequest.from_dict(put_grant_setting_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


