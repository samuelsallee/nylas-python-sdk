# EventDate

The date on which the event occurs, without a clock-based start or end time (for example, a birthday or holiday).

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**var_date** | **str** | The date of the event, in [ISO 8601 format](https://en.wikipedia.org/wiki/ISO_8601#Calendar_dates). | [optional] 

## Example

```python
from nylas_python_sdk.models.event_date import EventDate

# TODO update the JSON string below
json = "{}"
# create an instance of EventDate from a JSON string
event_date_instance = EventDate.from_json(json)
# print the JSON string representation of the object
print(EventDate.to_json())

# convert the object into a dict
event_date_dict = event_date_instance.to_dict()
# create an instance of EventDate from a dict
event_date_from_dict = EventDate.from_dict(event_date_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


