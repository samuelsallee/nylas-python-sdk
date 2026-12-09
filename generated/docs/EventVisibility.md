# EventVisibility

(Not supported for iCloud events) Specifies whether the event is `public` or `private`. If not defined, Nylas uses the account's default provider settings. For Google and Microsoft, event visibility is `public` by default.  The `default` enum value is only valid for Google events, where it defers to the calendar's own sharing settings. Microsoft and EWS events only support `public` and `private`; sending `default` for these providers returns a 400 error.  For Agent Account and virtual calendar events, you can explicitly set `visibility` to `private` or `public` on create and update requests, and the value is returned on read. If not set, virtual calendar events default to `public` behavior.

## Enum

* `DEFAULT` (value: `'default'`)

* `PRIVATE` (value: `'private'`)

* `PUBLIC` (value: `'public'`)

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


