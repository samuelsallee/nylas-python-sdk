# EventStatus

(Not supported for iCloud) The status of the event. You can't set this field when creating or updating an event. If you're the organizer of the event and you want to reply \"maybe\" or \"no\" to the invitation, use the [Send RSVP endpoint](/docs/reference/api/events/send-rsvp/) instead.  For Google events, a `cancelled` status indicates that the event was an occurrence of a recurring event, and that the occurrence has been cancelled by the event organizer.  For Microsoft and EWS events, a `cancelled` status indicates that the event was organized by someone else, and the organizer cancelled or deleted the event.

## Enum

* `CONFIRMED` (value: `'confirmed'`)

* `CANCELLED` (value: `'cancelled'`)

* `MAYBE` (value: `'maybe'`)

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


