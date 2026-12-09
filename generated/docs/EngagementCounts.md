# EngagementCounts

Engagement counts. Each message counts on the day it was sent, so a message sent last week and opened today adds to last week's numbers.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**tracked_opens** | **int** | The number of messages sent with open tracking on. | [optional] 
**tracked_links** | **int** | The number of messages sent with link click tracking on. | [optional] 
**opened** | **int** | The number of messages with open tracking that were opened at least once. | [optional] 
**clicked** | **int** | The number of messages with link click tracking that had at least one click. | [optional] 
**opens_total** | **int** | The number of opens, including repeat opens. | [optional] 
**clicks_total** | **int** | The number of link clicks, including repeat clicks. | [optional] 

## Example

```python
from nylas_python_sdk.models.engagement_counts import EngagementCounts

# TODO update the JSON string below
json = "{}"
# create an instance of EngagementCounts from a JSON string
engagement_counts_instance = EngagementCounts.from_json(json)
# print the JSON string representation of the object
print(EngagementCounts.to_json())

# convert the object into a dict
engagement_counts_dict = engagement_counts_instance.to_dict()
# create an instance of EngagementCounts from a dict
engagement_counts_from_dict = EngagementCounts.from_dict(engagement_counts_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


