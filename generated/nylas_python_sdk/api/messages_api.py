"""
    Nylas API

    The Nylas API is designed using the [REST](https://en.wikipedia.org/wiki/Representational_State_Transfer) ideology to provide simple and predictable URIs to access and modify objects. Requests support [standard HTTP methods](https://www.w3.org/Protocols/rfc2616/rfc2616-sec9.html) like `GET`, `PUT`, `POST`, and `DELETE`, and [standard status codes](https://www.w3.org/Protocols/rfc2616/rfc2616-sec10.html). Response bodies are always UTF-8 encoded JSON objects, unless explicitly documented otherwise.  You can use the [Nylas Postman collection](https://www.postman.com/trynylas/workspace/nylas-api/overview) to quickly start using the Nylas APIs. For more information, check out the [Nylas Postman collection documentation](/docs/v3/api-references/postman/).  [<img src=\"https://run.pstmn.io/button.svg\" alt=\"Run In Postman\" style=\"width: 128px; height: 32px;\">](https://god.gw.postman.com/run-collection/21157315-b864762a-ddbb-4e08-bcc5-e87bb51a825a?action=collection%2Ffork&source=rip_markdown&collection-url=entityId%3D21157315-b864762a-ddbb-4e08-bcc5-e87bb51a825a%26entityType%3Dcollection%26workspaceId%3De36cf1fc-a749-494d-9c8c-f3c28f18c342#?env%5Bv3%20Environment%5D=W3sia2V5IjoiYmFzZVVybCIsInZhbHVlIjoiaHR0cHM6Ly9hcGkudXMubnlsYXMuY29tIiwidHlwZSI6ImRlZmF1bHQiLCJkZXNjcmlwdGlvbiI6Ik55bGFzIEFQSSBiYXNlIFVSTC4gVXNlIGh0dHBzOi8vYXBpLmV1Lm55bGFzLmNvbSBmb3IgdGhlIEVVIHJlZ2lvbi4iLCJlbmFibGVkIjp0cnVlfSx7ImtleSI6ImJlYXJlclRva2VuIiwidmFsdWUiOiIiLCJ0eXBlIjoic2VjcmV0IiwiZGVzY3JpcHRpb24iOiJZb3VyIE55bGFzIEFQSSBrZXkgZnJvbSB0aGUgRGFzaGJvYXJkIChodHRwczovL2Rhc2hib2FyZC5ueWxhcy5jb20pLiBVc2VkIGZvciBhbGwgYXV0aGVudGljYXRlZCByZXF1ZXN0cy4iLCJlbmFibGVkIjp0cnVlfSx7ImtleSI6ImdyYW50X2lkIiwidmFsdWUiOiIiLCJ0eXBlIjoiZGVmYXVsdCIsImRlc2NyaXB0aW9uIjoiVGhlIGdyYW50IElEIHJlcHJlc2VudGluZyBhbiBlbmQgdXNlcidzIGNvbm5lY3RlZCBhY2NvdW50LiBSZXF1aXJlZCBmb3IgRUNDICYgU2NoZWR1bGVyIGNvbGxlY3Rpb25zLiBGaW5kIHRoaXMgaW4gdGhlIERhc2hib2FyZCB1bmRlciBHcmFudHMuIiwiZW5hYmxlZCI6dHJ1ZX0seyJrZXkiOiJhY2Nlc3NfdG9rZW4iLCJ2YWx1ZSI6IiIsInR5cGUiOiJzZWNyZXQiLCJkZXNjcmlwdGlvbiI6IkEgdXNlci1sZXZlbCBhY2Nlc3MgdG9rZW4gcmV0dXJuZWQgZnJvbSB0aGUgT0F1dGggZmxvdy4gQWx0ZXJuYXRpdmUgdG8gdXNpbmcgQVBJIGtleSArIGdyYW50X2lkIGZvciBwZXItdXNlciBhdXRoLiIsImVuYWJsZWQiOnRydWV9LHsia2V5IjoiYXBwbGljYXRpb25faWQiLCJ2YWx1ZSI6IiIsInR5cGUiOiJkZWZhdWx0IiwiZGVzY3JpcHRpb24iOiJZb3VyIE55bGFzIGFwcGxpY2F0aW9uIElELiBBdXRvLXNldCBieSB0aGUgJ1ZlcmlmeSBBUEkga2V5JyByZXF1ZXN0IGluIHRoZSBBZG1pbiBjb2xsZWN0aW9uLiIsImVuYWJsZWQiOnRydWV9LHsia2V5IjoicHJvdmlkZXIiLCJ2YWx1ZSI6Imdvb2dsZSIsInR5cGUiOiJkZWZhdWx0IiwiZGVzY3JpcHRpb24iOiJBdXRoIHByb3ZpZGVyIGZvciBjb25uZWN0b3Igb3BlcmF0aW9uczogZ29vZ2xlLCBtaWNyb3NvZnQsIGltYXAsIG9yIHZpcnR1YWwtY2FsZW5kYXIuIiwiZW5hYmxlZCI6dHJ1ZX0seyJrZXkiOiJjYWxsYmFja19pZCIsInZhbHVlIjoiIiwidHlwZSI6ImRlZmF1bHQiLCJkZXNjcmlwdGlvbiI6IlJlZGlyZWN0IFVSSSBJRC4gU2V0IGFmdGVyIGNyZWF0aW5nIGEgY2FsbGJhY2sgVVJJIGluIHRoZSBBZG1pbiBjb2xsZWN0aW9uLiIsImVuYWJsZWQiOnRydWV9LHsia2V5IjoiY3JlZGVudGlhbF9pZCIsInZhbHVlIjoiIiwidHlwZSI6ImRlZmF1bHQiLCJkZXNjcmlwdGlvbiI6IkNvbm5lY3RvciBjcmVkZW50aWFsIElEIGZvciBzZXJ2aWNlIGFjY291bnRzIG9yIGFwcCBwYXNzd29yZHMuIiwiZW5hYmxlZCI6dHJ1ZX0seyJrZXkiOiJ3ZWJob29rX2lkIiwidmFsdWUiOiIiLCJ0eXBlIjoiZGVmYXVsdCIsImRlc2NyaXB0aW9uIjoiV2ViaG9vayBkZXN0aW5hdGlvbiBJRC4gU2V0IGFmdGVyIGNyZWF0aW5nIGEgd2ViaG9vay4iLCJlbmFibGVkIjp0cnVlfSx7ImtleSI6ImNoYW5uZWxfaWQiLCJ2YWx1ZSI6IiIsInR5cGUiOiJkZWZhdWx0IiwiZGVzY3JpcHRpb24iOiJQdWIvU3ViIGNoYW5uZWwgSUQuIFNldCBhZnRlciBjcmVhdGluZyBhIGNoYW5uZWwuIiwiZW5hYmxlZCI6dHJ1ZX0seyJrZXkiOiJ3b3Jrc3BhY2VfaWQiLCJ2YWx1ZSI6IiIsInR5cGUiOiJkZWZhdWx0IiwiZGVzY3JpcHRpb24iOiJXb3Jrc3BhY2UgSUQgZm9yIGdyYW50IGdyb3VwaW5nICYgb3JnYW5pemF0aW9uLiIsImVuYWJsZWQiOnRydWV9LHsia2V5IjoiYXBpX2tleV9pZCIsInZhbHVlIjoiIiwidHlwZSI6ImRlZmF1bHQiLCJkZXNjcmlwdGlvbiI6IkFQSSBrZXkgcmVzb3VyY2UgSUQgKG5vdCB0aGUga2V5IGl0c2VsZikuIFVzZWQgZm9yIG1hbmFnaW5nIEFQSSBrZXlzIHZpYSB0aGUgQWRtaW4gQVBJLiIsImVuYWJsZWQiOnRydWV9LHsia2V5IjoibnlsYXNfY2xpZW50X2lkIiwidmFsdWUiOiIiLCJ0eXBlIjoiZGVmYXVsdCIsImRlc2NyaXB0aW9uIjoiWW91ciBOeWxhcyBhcHBsaWNhdGlvbidzIGNsaWVudCBJRC4gVXNlZCBpbiBob3N0ZWQgT0F1dGggYXV0aG9yaXphdGlvbiBVUkxzLiIsImVuYWJsZWQiOnRydWV9LHsia2V5IjoibnlsYXNfY2xpZW50X3NlY3JldCIsInZhbHVlIjoiIiwidHlwZSI6InNlY3JldCIsImRlc2NyaXB0aW9uIjoiWW91ciBOeWxhcyBhcHBsaWNhdGlvbidzIGNsaWVudCBzZWNyZXQuIFVzZWQgaW4gdGhlIE9BdXRoIHRva2VuIGV4Y2hhbmdlIHN0ZXAuIiwiZW5hYmxlZCI6dHJ1ZX0seyJrZXkiOiJyZWRpcmVjdF91cmkiLCJ2YWx1ZSI6IiIsInR5cGUiOiJkZWZhdWx0IiwiZGVzY3JpcHRpb24iOiJPQXV0aCBjYWxsYmFjayBVUkwgcmVnaXN0ZXJlZCB3aXRoIHlvdXIgTnlsYXMgYXBwbGljYXRpb24uIiwiZW5hYmxlZCI6dHJ1ZX0seyJrZXkiOiJyZXNwb25zZV90eXBlIiwidmFsdWUiOiJjb2RlIiwidHlwZSI6ImRlZmF1bHQiLCJkZXNjcmlwdGlvbiI6Ik9BdXRoIHJlc3BvbnNlIHR5cGUuIFVzZSAnY29kZScgZm9yIHNlcnZlci1zaWRlIGF1dGggKHJlY29tbWVuZGVkKSBvciAndG9rZW4nIGZvciBjbGllbnQtc2lkZS4iLCJlbmFibGVkIjp0cnVlfSx7ImtleSI6ImNvZGUiLCJ2YWx1ZSI6IiIsInR5cGUiOiJkZWZhdWx0IiwiZGVzY3JpcHRpb24iOiJBdXRob3JpemF0aW9uIGNvZGUgcmV0dXJuZWQgZnJvbSBob3N0ZWQgT0F1dGguIFVzZWQgdG8gZXhjaGFuZ2UgZm9yIGFuIGFjY2VzcyB0b2tlbi4iLCJlbmFibGVkIjp0cnVlfSx7ImtleSI6ImlkX3Rva2VuIiwidmFsdWUiOiIiLCJ0eXBlIjoiZGVmYXVsdCIsImRlc2NyaXB0aW9uIjoiSUQgdG9rZW4gZm9yIGN1c3RvbSBhdXRoZW50aWNhdGlvbiBmbG93cy4iLCJlbmFibGVkIjp0cnVlfSx7ImtleSI6ImVtYWlsIiwidmFsdWUiOiIiLCJ0eXBlIjoiZGVmYXVsdCIsImRlc2NyaXB0aW9uIjoiRW1haWwgYWRkcmVzcyB1c2VkIGFzIGxvZ2luX2hpbnQgaW4gT0F1dGggZmxvd3MuIFByZS1maWxscyB0aGUgcHJvdmlkZXIgc2lnbi1pbiBwYWdlLiIsImVuYWJsZWQiOnRydWV9LHsia2V5IjoiZ29vZ2xlX2NsaWVudF9pZCIsInZhbHVlIjoiIiwidHlwZSI6ImRlZmF1bHQiLCJkZXNjcmlwdGlvbiI6IllvdXIgR29vZ2xlIE9BdXRoIGNsaWVudCBJRC4gVXNlZCB3aGVuIGNyZWF0aW5nIGEgR29vZ2xlIGNvbm5lY3Rvci4iLCJlbmFibGVkIjp0cnVlfSx7ImtleSI6Imdvb2dsZV9jbGllbnRfc2VjcmV0IiwidmFsdWUiOiIiLCJ0eXBlIjoic2VjcmV0IiwiZGVzY3JpcHRpb24iOiJZb3VyIEdvb2dsZSBPQXV0aCBjbGllbnQgc2VjcmV0LiBVc2VkIHdoZW4gY3JlYXRpbmcgYSBHb29nbGUgY29ubmVjdG9yLiIsImVuYWJsZWQiOnRydWV9LHsia2V5IjoiY2FsZW5kYXJfaWQiLCJ2YWx1ZSI6IiIsInR5cGUiOiJkZWZhdWx0IiwiZGVzY3JpcHRpb24iOiJDYWxlbmRhciBJRC4gQ2FuIGJlIHRoZSBncmFudCdzIGVtYWlsIGFkZHJlc3Mgb3IgJ3ByaW1hcnknIGZvciB0aGUgZGVmYXVsdCBjYWxlbmRhci4iLCJlbmFibGVkIjp0cnVlfSx7ImtleSI6ImV2ZW50X2lkIiwidmFsdWUiOiIiLCJ0eXBlIjoiZGVmYXVsdCIsImRlc2NyaXB0aW9uIjoiRXZlbnQgSUQuIEF1dG8tc2V0IGJ5IHRlc3Qgc2NyaXB0cyB3aGVuIGNyZWF0aW5nIG9yIGxpc3RpbmcgZXZlbnRzLiIsImVuYWJsZWQiOnRydWV9LHsia2V5IjoibWVzc2FnZV9pZCIsInZhbHVlIjoiIiwidHlwZSI6ImRlZmF1bHQiLCJkZXNjcmlwdGlvbiI6Ik1lc3NhZ2UgSUQuIEF1dG8tc2V0IGJ5IHRlc3Qgc2NyaXB0cyB3aGVuIGxpc3Rpbmcgb3Igc2VuZGluZyBtZXNzYWdlcy4iLCJlbmFibGVkIjp0cnVlfSx7ImtleSI6InRocmVhZF9pZCIsInZhbHVlIjoiIiwidHlwZSI6ImRlZmF1bHQiLCJkZXNjcmlwdGlvbiI6IlRocmVhZCBJRC4gQXV0by1zZXQgYnkgdGVzdCBzY3JpcHRzIHdoZW4gbGlzdGluZyB0aHJlYWRzLiIsImVuYWJsZWQiOnRydWV9LHsia2V5IjoiZHJhZnRfaWQiLCJ2YWx1ZSI6IiIsInR5cGUiOiJkZWZhdWx0IiwiZGVzY3JpcHRpb24iOiJEcmFmdCBJRC4gQXV0by1zZXQgYnkgdGVzdCBzY3JpcHRzIHdoZW4gY3JlYXRpbmcgZHJhZnRzLiIsImVuYWJsZWQiOnRydWV9LHsia2V5IjoiZm9sZGVyX2lkIiwidmFsdWUiOiIiLCJ0eXBlIjoiZGVmYXVsdCIsImRlc2NyaXB0aW9uIjoiRm9sZGVyIG9yIGxhYmVsIElELiBBdXRvLXNldCBieSB0ZXN0IHNjcmlwdHMgd2hlbiBsaXN0aW5nIGZvbGRlcnMuIiwiZW5hYmxlZCI6dHJ1ZX0seyJrZXkiOiJhdHRhY2htZW50X2lkIiwidmFsdWUiOiIiLCJ0eXBlIjoiZGVmYXVsdCIsImRlc2NyaXB0aW9uIjoiQXR0YWNobWVudCBJRC4gQXV0by1zZXQgYnkgdGVzdCBzY3JpcHRzIHdoZW4gbGlzdGluZyBtZXNzYWdlIGF0dGFjaG1lbnRzLiIsImVuYWJsZWQiOnRydWV9LHsia2V5IjoiY29udGFjdF9pZCIsInZhbHVlIjoiIiwidHlwZSI6ImRlZmF1bHQiLCJkZXNjcmlwdGlvbiI6IkNvbnRhY3QgSUQuIEF1dG8tc2V0IGJ5IHRlc3Qgc2NyaXB0cyB3aGVuIGxpc3Rpbmcgb3IgY3JlYXRpbmcgY29udGFjdHMuIiwiZW5hYmxlZCI6dHJ1ZX0seyJrZXkiOiJub3RldGFrZXJfaWQiLCJ2YWx1ZSI6IiIsInR5cGUiOiJkZWZhdWx0IiwiZGVzY3JpcHRpb24iOiJOb3RldGFrZXIgSUQuIFNldCBhZnRlciBpbnZpdGluZyBhIG5vdGV0YWtlciBib3QgdG8gYSBtZWV0aW5nLiIsImVuYWJsZWQiOnRydWV9LHsia2V5IjoidGVtcGxhdGVfaWQiLCJ2YWx1ZSI6IiIsInR5cGUiOiJkZWZhdWx0IiwiZGVzY3JpcHRpb24iOiJNZXNzYWdlIHRlbXBsYXRlIElELiBBdXRvLXNldCBieSB0ZXN0IHNjcmlwdHMgd2hlbiBjcmVhdGluZyB0ZW1wbGF0ZXMuIiwiZW5hYmxlZCI6dHJ1ZX0seyJrZXkiOiJ3b3JrZmxvd19pZCIsInZhbHVlIjoiIiwidHlwZSI6ImRlZmF1bHQiLCJkZXNjcmlwdGlvbiI6IldvcmtmbG93IElELiBBdXRvLXNldCBieSB0ZXN0IHNjcmlwdHMgd2hlbiBjcmVhdGluZyB3b3JrZmxvd3MuIiwiZW5hYmxlZCI6dHJ1ZX0seyJrZXkiOiJzY2hlZHVsZV9pZCIsInZhbHVlIjoiIiwidHlwZSI6ImRlZmF1bHQiLCJkZXNjcmlwdGlvbiI6IlNjaGVkdWxlIElEIGZvciBFeHRyYWN0QUkgb3BlcmF0aW9ucy4iLCJlbmFibGVkIjp0cnVlfSx7ImtleSI6ImRvbWFpbl9uYW1lIiwidmFsdWUiOiIiLCJ0eXBlIjoiZGVmYXVsdCIsImRlc2NyaXB0aW9uIjoiRG9tYWluIG5hbWUgZm9yIGN1c3RvbSBkb21haW4gb3BlcmF0aW9ucy4iLCJlbmFibGVkIjp0cnVlfSx7ImtleSI6ImNvbmZpZ3VyYXRpb25faWQiLCJ2YWx1ZSI6IiIsInR5cGUiOiJkZWZhdWx0IiwiZGVzY3JpcHRpb24iOiJTY2hlZHVsZXIgY29uZmlndXJhdGlvbiBJRC4gQXV0by1zZXQgYnkgdGVzdCBzY3JpcHRzIHdoZW4gY3JlYXRpbmcgYSBjb25maWd1cmF0aW9uLiIsImVuYWJsZWQiOnRydWV9LHsia2V5Ijoic2Vzc2lvbl9pZCIsInZhbHVlIjoiIiwidHlwZSI6ImRlZmF1bHQiLCJkZXNjcmlwdGlvbiI6IlNjaGVkdWxlciBzZXNzaW9uIElELiBBdXRvLXNldCBieSB0ZXN0IHNjcmlwdHMgd2hlbiBjcmVhdGluZyBhIHNlc3Npb24uIiwiZW5hYmxlZCI6dHJ1ZX0seyJrZXkiOiJib29raW5nX2lkIiwidmFsdWUiOiIiLCJ0eXBlIjoiZGVmYXVsdCIsImRlc2NyaXB0aW9uIjoiQm9va2luZyBJRC4gQXV0by1zZXQgYnkgdGVzdCBzY3JpcHRzIHdoZW4gY3JlYXRpbmcgYSBib29raW5nLiIsImVuYWJsZWQiOnRydWV9LHsia2V5IjoiZ3JvdXBfZXZlbnRfaWQiLCJ2YWx1ZSI6IiIsInR5cGUiOiJkZWZhdWx0IiwiZGVzY3JpcHRpb24iOiJHcm91cCBldmVudCBJRCBmb3IgY29sbGFib3JhdGl2ZSBzY2hlZHVsaW5nIHdpdGggbXVsdGlwbGUgcGFydGljaXBhbnRzLiIsImVuYWJsZWQiOnRydWV9LHsia2V5Ijoic2NoZWR1bGVyU2Vzc2lvblRva2VuIiwidmFsdWUiOiIiLCJ0eXBlIjoic2VjcmV0IiwiZGVzY3JpcHRpb24iOiJTaG9ydC1saXZlZCBzZXNzaW9uIHRva2VuIGZvciBwdWJsaWMtZmFjaW5nIFNjaGVkdWxlciBlbmRwb2ludHMgKEF2YWlsYWJpbGl0eSwgQm9va2luZ3MpLiBDcmVhdGVkIHZpYSB0aGUgU2Vzc2lvbnMgZW5kcG9pbnQuIiwiZW5hYmxlZCI6dHJ1ZX0seyJrZXkiOiJ2Ml9zY2hlZHVsZXJfc2x1ZyIsInZhbHVlIjoiIiwidHlwZSI6ImRlZmF1bHQiLCJkZXNjcmlwdGlvbiI6IlNsdWcgZnJvbSBhIHYyIFNjaGVkdWxlciBwYWdlLiBVc2VkIGZvciBtaWdyYXRpbmcgdjIgc2NoZWR1bGluZyBwYWdlcyB0byB2MyBjb25maWd1cmF0aW9ucy4iLCJlbmFibGVkIjp0cnVlfSx7ImtleSI6InBhZ2VfdG9rZW4iLCJ2YWx1ZSI6IiIsInR5cGUiOiJkZWZhdWx0IiwiZGVzY3JpcHRpb24iOiJQYWdpbmF0aW9uIGN1cnNvci4gUGFzcyB0aGUgbmV4dF9jdXJzb3IgdmFsdWUgZnJvbSBhIGxpc3QgcmVzcG9uc2UgdG8gZ2V0IHRoZSBuZXh0IHBhZ2Ugb2YgcmVzdWx0cy4iLCJlbmFibGVkIjp0cnVlfV0=)  ## Enable compression to optimize performance  The Email, Calendar, Contacts, and Scheduler APIs return gzip-compressed responses when your request includes the [`Accept-Encoding: gzip`](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Accept-Encoding) header. Most HTTP libraries negotiate and decompress gzip responses automatically. With curl, use `--compressed`. Nylas skips compression for responses under about 200 bytes.  Compression pairs well with [query parameters](#query-parameters) that limit the number of objects returned and [field selection](#reduce-response-size-with-field-selection) that limits which fields come back in each object. For the full walkthrough, including webhook, Pub/Sub, and SNS compression, see [Reducing payload size with compression](/docs/dev-guide/best-practices/compression/).  ## Query parameters  Nylas allows you to include query parameters in `GET` requests that return a list of results. Query parameters let you narrow the results Nylas returns, meaning fewer requests to the provider and less data for your application to sift through. For more information, see [Rate limits in Nylas](/docs/dev-guide/platform/rate-limits/).  The table below shows the query parameters you can use for the `GET` requests in the Email, Calendar, Contacts, and Notetaker APIs.  | Endpoint                                                                                          | Query parameters                                                                                                                                                                                                                                                                               | | :------------------------------------------------------------------------------------------------ | :--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | | [`GET /v3/grants/<NYLAS_GRANT_ID>/calendars`](/docs/reference/api/calendar/get-all-calendars/)    | `limit`, `page_token`, `metadata_pair`, `select`                                                                                                                                                                                                                                               | | [`GET /v3/grants/<NYLAS_GRANT_ID>/events`](/docs/reference/api/events/get-all-events/)            | `calendar_id` (required), `limit`, `page_token`, `show_cancelled`, `title`, `description`, `ical_uid`, `location`, `start`, `end`, `master_event_id`, `metadata_pair`, `busy`, `updated_before`, `updated_after`, `attendees`, `event_type`, `expand_recurring`, `tentative_as_busy`, `select` | | [`GET /v3/grants/<NYLAS_GRANT_ID>/drafts`](/docs/reference/api/drafts/get-drafts/)                | `limit`, `page_token`, `subject`, `any_email`, `to`, `cc`, `bcc`, `starred`, `thread_id`, `has_attachment`, `query_imap`, `select`                                                                                                                                                             | | [`GET /v3/grants/<NYLAS_GRANT_ID>/messages`](/docs/reference/api/messages/get-messages/)          | `limit`, `page_token`, `subject`, `any_email`, `to`, `from`, `cc`, `bcc`, `in`, `unread`, `starred`, `thread_id`, `received_before`, `received_after`, `has_attachment`, `fields`, `search_query_native`, `metadata_pair`, `query_imap`, `shared_from`, `select`                               | | [`GET /v3/grants/<NYLAS_GRANT_ID>/threads`](/docs/reference/api/threads/get-threads/)             | `limit`, `page_token`, `subject`, `any_email`, `to`, `from`, `cc`, `bcc`, `in`, `unread`, `starred`, `latest_message_before`, `latest_message_after`, `has_attachment`, `search_query_native`, `earliest_message_date`, `shared_folder_id`, `shared_from`, `select`                            | | [`GET /v3/grants/<NYLAS_GRANT_ID>/folders`](/docs/reference/api/folders/get-folder/)              | `limit`, `page_token`, `parent_id`, `include_hidden_folders`, `shared_from`, `single_level`, `select`                                                                                                                                                                                          | | [`GET /v3/grants/<NYLAS_GRANT_ID>/contacts`](/docs/reference/api/contacts/list-contact/)          | `limit`, `page_token`, `email`, `phone_number`, `source`, `group`, `recurse`, `metadata_pair`, `select`                                                                                                                                                                                        | | [`GET /v3/grants/<NYLAS_GRANT_ID>/notetakers`](/docs/reference/api/notetaker/get-all-notetakers/) | `limit`, `page_token`, `prev_page_token`, `join_time_start`, `join_time_end`, `state`, `order_by`, `order_direction`                                                                                                                                                                           |  You can use the `limit` parameter to set the maximum number of results Nylas returns for your request. Nylas recommends setting a lower `limit` if you encounter rate limits on the provider. For more information, see [Avoiding rate limits in Nylas](/docs/dev-guide/best-practices/rate-limits/).  Nylas supports case-insensitive partial matches for some query parameters:  - `description`, `location`, and `title` in [Get all Events requests](/docs/reference/api/events/get-all-events/). - `subject` in [Get all Messages](/docs/reference/api/messages/get-messages/), [Get all Drafts](/docs/reference/api/drafts/get-drafts/), and [Get all Threads](/docs/reference/api/threads/get-threads/) requests.  If the specified field contains the query term, Nylas matches it regardless of the case. For example, if you set the `subject` query parameter to `march` in a Get all Messages request, Nylas might return the following messages:  - \"Company **March** Meeting\" - \"Today in history: Mussolini's **march** on Rome\" - \"Your coupon code: **mARch**\"  Since Nylas matches keywords, it won't return the following messages:  - \"Confirmation code: abc**March**123\" - \"**M**cDonald's golden **arch**es\"  ## Pagination  Nylas might return multiple pages of data when you make a \"Get all\" request (for example, [Get all Events](/docs/reference/api/events/get-all-events/)). When this happens, Nylas includes the `next_cursor` field in its response. You can pass the value of `next_cursor` as the `page_token` query parameter in your next request to get the next page of results.  You can use the `limit` parameter to specify the maximum number of results you want in one page of data. If you see rate limits from the provider, try using a smaller `limit` value.  | Query Parameter | Type    | Description                                                                                                                       | | :-------------- | :------ | :-------------------------------------------------------------------------------------------------------------------------------- | | `limit`         | integer | The number of objects to return, up to a maximum of `200` (defaults to `50`).                                                     | | `page_token`    | string  | An identifier that specifies which page of data to return. This value should be taken from the `next_cursor` response body field. |  ## Updating objects  `PUT` and `PATCH` requests behave similarly in Nylas: when you make a request, Nylas replaces all data in the nested object with the information you define. Because of this, your request might fail if you don't include all mandatory fields.  Nylas doesn't erase the data from fields that you don't include in your request, so you can define only the mandatory fields and any that you want to update.  ## Grant ID patterns  Nylas supports multiple patterns for identifying grants in API calls. This flexibility allows you to reference grants using the identifier that's most convenient for your application, whether that's the Nylas grant ID, the user's email address, an external ID from your system, or a special shorthand syntax.  All endpoint paths that include `{grant_id}` support these patterns. For example, you can use any of these patterns with endpoints like `/v3/grants/{grant_id}/messages`, `/v3/grants/{grant_id}/events`, `/v3/grants/{grant_id}/contacts`, and others.  | Pattern                  | Description                                                                                                                                                                                                             | Authorization           | | :----------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :---------------------- | | `<grant_id>`             | The Nylas grant ID (for example, `GET /v3/grants/e19f8e1a-eb1c-4673-b602-ba4a189b18bd/messages`). This is the standard format.                                                                                          | API key or access token | | `grant:<grant_id>`       | Explicitly prefixed Nylas grant ID (for example, `GET /v3/grants/grant:e19f8e1a-eb1c-4673-b602-ba4a189b18bd/messages`). This format is useful for clarity when working with multiple identifier types.                  | API key or access token | | `<email_address>`        | The email address associated with the grant (for example, `GET /v3/grants/user@example.com/messages`). Nylas looks up the grant associated with this email address.                                                     | API key or access token | | `email:<email_address>`  | Explicitly prefixed email address (for example, `GET /v3/grants/email:user@example.com/messages`). This format is useful for clarity when the email address might be ambiguous.                                         | API key or access token | | `external:<external_id>` | An external ID from your system (for example, `GET /v3/grants/external:user-12345/messages`). This allows you to reference grants using your own identifiers. For more information, see the External IDs documentation. | API key or access token | | `me`                     | A special shorthand syntax (for example, `GET /v3/grants/me/messages`). Nylas looks up the grant associated with the request's access token.                                                                            | Access token only       |  The `me` syntax is particularly useful for client-side applications where you authenticate end users with access tokens. You can't use this syntax with API key authorization, because there is no grant associated with an API key.  ## Metadata  You can use the `metadata` object to add key-value pairs to Calendar, Event, Message, Draft, and Contact objects so you can store custom data with them. Contact Groups don't support metadata. Keys and values must be strings, and metadata can't be nested. If you want to filter on metadata, you must write values to one of the five [Nylas-specific keys](#metadata-keys-and-filtering).  For more information, see the [Metadata documentation](/docs/dev-guide/metadata/).  ### Metadata keys and filtering  Nylas reserves five metadata keys (`key1`, `key2`, `key3`, `key4`, `key5`) and indexes their contents. In availability requests, Nylas uses `key5` to identify events that count towards the round-robin calculation. Scheduler sets `key5` to the Configuration ID on the events it books. For more information, see [Group availability and booking best practices](/docs/v3/calendar/group-booking/#round-robin-max-fairness-groups).  You can add values to each of these reserved keys, and filter by them with the `metadata_pair` query parameter, as in the following examples:  - `https://api.us.nylas.com/v3/grants/<NYLAS_GRANT_ID>/calendars?metadata_pair=key1:on-site` - `https://api.us.nylas.com/v3/grants/<NYLAS_GRANT_ID>/events?calendar_id=<CALENDAR_ID>&metadata_pair=key1:on-site` - `https://api.us.nylas.com/v3/grants/<NYLAS_GRANT_ID>/contacts?metadata_pair=key1:customer-123`  You can't combine `metadata_pair` with provider filters. For example, `https://api.us.nylas.com/v3/grants/<NYLAS_GRANT_ID>/calendars?metadata_pair=key1:plan-party&title=Birthday` returns an error. Event and Calendar queries accept `calendar_id`, `start`, `end`, and pagination parameters alongside `metadata_pair`. When you filter Messages or Drafts with `metadata_pair`, you can combine it only with `limit`, `page_token`, `select`, and `fields`. All other query parameters, including date filters like `received_before` and `received_after`, count as provider filters, and Nylas returns an error.  Results filtered by `metadata_pair` aren't returned in date order. Nylas pages through them oldest-tagged first, in the order metadata was first added to each object, so recently tagged objects appear on the last pages. To find them, follow `next_cursor` until the last page. The order of objects within a single page isn't guaranteed.  For Contacts, you can't combine `metadata_pair` with `email`, `phone_number`, `group`, `recurse`, or a non-default `source`. Pagination with `limit` and `page_token` is supported. Metadata is owned by Nylas and is never written to the provider's contact or vCard. Omitting `metadata` from an update preserves it, sending an object replaces it, and sending `{}` clears it.  ## Reduce response size with field selection  Field selection allows you to use the `select` query parameter to specify which fields you want Nylas to include in the response.  You can use field selection for all Nylas API endpoints, _except_ the following:  - All `DELETE` endpoints. - All Attachments endpoints. - All Smart Compose endpoints. - The Send Message endpoint. - The Create a Draft endpoint.  Field selection helps to reduce the size of the response, improves latency, and helps you avoid rate limiting issues. You can also use it in cases where you want to avoid working with information from your users that you think might be sensitive.  Field selection can evaluate top-level object fields only. You cannot use it to return only nested fields.  <div id=\"admonition-info\">📝 <b>Note</b>: Nylas strongly suggests you always use field selection, so you only get the data that you need.</div>  For example, the following request specifies Nylas should return only the `id` and `name` fields of the Calendar object.  ```bash curl --request GET \\   --url 'https://api.us.nylas.com/v3/grants/me/calendars?select=id,name' ```  The response payload includes only the `id` and `name` fields in the `data` object, as in the example below.  ```json {   \"request_id\": \"5fa64c92-e840-4357-86b9-2aa364d35b88\",   \"data\": [     {       \"id\": \"5d3qmne77v32r8l4phyuksl2x\",       \"name\": \"My Calendar\"     },     {       \"id\": \"5d3qmne77v32r23aphyuksl2x\",       \"name\": \"My Calendar 2\"     }   ] } ```  ## Nylas encoding  Response bodies are always UTF-8 encoded JSON objects, unless explicitly documented otherwise. 

    The version of the OpenAPI document: v3
    Generated by OpenAPI Generator (https://openapi-generator.tech)

    Do not edit the class manually.
"""  # noqa: E501


import warnings
from pydantic import validate_call, Field, StrictFloat, StrictStr, StrictInt
from typing import Any, Dict, List, Optional, Tuple, Union
from typing_extensions import Annotated

from pydantic import Field, StrictBool, StrictInt, StrictStr, field_validator
from typing import Optional
from typing_extensions import Annotated
from nylas_python_sdk.models.clean_messages_request import CleanMessagesRequest
from nylas_python_sdk.models.delete_bookings_id200_response import DeleteBookingsId200Response
from nylas_python_sdk.models.inline_object import InlineObject
from nylas_python_sdk.models.inline_object31 import InlineObject31
from nylas_python_sdk.models.inline_object32 import InlineObject32
from nylas_python_sdk.models.inline_object33 import InlineObject33
from nylas_python_sdk.models.inline_object34 import InlineObject34
from nylas_python_sdk.models.inline_object35 import InlineObject35
from nylas_python_sdk.models.inline_object36 import InlineObject36
from nylas_python_sdk.models.message_update_payload import MessageUpdatePayload
from nylas_python_sdk.models.send_message_request import SendMessageRequest

from nylas_python_sdk.api_client import ApiClient, RequestSerialized
from nylas_python_sdk.api_response import ApiResponse
from nylas_python_sdk.rest import RESTResponseType
from nylas_python_sdk.sync_helper import run_sync


class MessagesApi:
    """NOTE: This class is auto generated by OpenAPI Generator
    Ref: https://openapi-generator.tech

    Do not edit the class manually.
    """

    def __init__(self, api_client=None) -> None:
        if api_client is None:
            api_client = ApiClient.get_default()
        self.api_client = api_client


    @validate_call
    async def clean_messages(
        self,
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.")],
        select: Annotated[Optional[StrictStr], Field(description="Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.")] = None,
        shared_from: Annotated[Optional[StrictStr], Field(description="(Microsoft only) When provided, Nylas returns items that were shared from the specified email address. It also accepts grant ID. This parameter only accepts single email address or grant ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information.")] = None,
        clean_messages_request: Optional[CleanMessagesRequest] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> InlineObject33:
        """Clean messages

        Removes extra information from structured messages.  **Note**: Nylas removes all extra information, such as HTML `script` and `style` tags, regardless of the configuration.  You can use the cleaned text to train AI and machine learning models with email data, pass email content to a large language model (LLM), or trigger automations.  Nylas cleans messages when you make the request, and doesn't cache or store the cleaned text. Nylas doesn't use your messages or the cleaned text to train models.

        :param grant_id: ID of the grant to access. Use `/me/` to refer to the grant associated with an access token. (required)
        :type grant_id: str
        :param select: Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.
        :type select: str
        :param shared_from: (Microsoft only) When provided, Nylas returns items that were shared from the specified email address. It also accepts grant ID. This parameter only accepts single email address or grant ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information.
        :type shared_from: str
        :param clean_messages_request:
        :type clean_messages_request: CleanMessagesRequest
        :param _request_timeout: timeout setting for this request. If one
                                 number provided, it will be total request
                                 timeout. It can also be a pair (tuple) of
                                 (connection, read) timeouts.
        :type _request_timeout: int, tuple(int, int), optional
        :param _request_auth: set to override the auth_settings for an a single
                              request; this effectively ignores the
                              authentication in the spec for a single request.
        :type _request_auth: dict, optional
        :param _content_type: force content-type for the request.
        :type _content_type: str, Optional
        :param _headers: set to override the headers for a single
                         request; this effectively ignores the headers
                         in the spec for a single request.
        :type _headers: dict, optional
        :param _host_index: set to override the host_index for a single
                            request; this effectively ignores the host_index
                            in the spec for a single request.
        :type _host_index: int, optional
        :return: Returns the result object.
        """ # noqa: E501

        _param = self._clean_messages_serialize(
            grant_id=grant_id,
            select=select,
            shared_from=shared_from,
            clean_messages_request=clean_messages_request,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "InlineObject33",
            '400': "Error2",
            '401': "Error9",
            '403': "Error11",
            '404': "Error10",
            '429': "Error6",
            '504': "Error1",
        }
        response_data = await self.api_client.call_api(
            *_param,
            _request_timeout=_request_timeout
        )
        await response_data.read()
        return self.api_client.response_deserialize(
            response_data=response_data,
            response_types_map=_response_types_map,
        ).data


    @validate_call
    async def clean_messages_with_http_info(
        self,
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.")],
        select: Annotated[Optional[StrictStr], Field(description="Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.")] = None,
        shared_from: Annotated[Optional[StrictStr], Field(description="(Microsoft only) When provided, Nylas returns items that were shared from the specified email address. It also accepts grant ID. This parameter only accepts single email address or grant ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information.")] = None,
        clean_messages_request: Optional[CleanMessagesRequest] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> ApiResponse[InlineObject33]:
        """Clean messages

        Removes extra information from structured messages.  **Note**: Nylas removes all extra information, such as HTML `script` and `style` tags, regardless of the configuration.  You can use the cleaned text to train AI and machine learning models with email data, pass email content to a large language model (LLM), or trigger automations.  Nylas cleans messages when you make the request, and doesn't cache or store the cleaned text. Nylas doesn't use your messages or the cleaned text to train models.

        :param grant_id: ID of the grant to access. Use `/me/` to refer to the grant associated with an access token. (required)
        :type grant_id: str
        :param select: Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.
        :type select: str
        :param shared_from: (Microsoft only) When provided, Nylas returns items that were shared from the specified email address. It also accepts grant ID. This parameter only accepts single email address or grant ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information.
        :type shared_from: str
        :param clean_messages_request:
        :type clean_messages_request: CleanMessagesRequest
        :param _request_timeout: timeout setting for this request. If one
                                 number provided, it will be total request
                                 timeout. It can also be a pair (tuple) of
                                 (connection, read) timeouts.
        :type _request_timeout: int, tuple(int, int), optional
        :param _request_auth: set to override the auth_settings for an a single
                              request; this effectively ignores the
                              authentication in the spec for a single request.
        :type _request_auth: dict, optional
        :param _content_type: force content-type for the request.
        :type _content_type: str, Optional
        :param _headers: set to override the headers for a single
                         request; this effectively ignores the headers
                         in the spec for a single request.
        :type _headers: dict, optional
        :param _host_index: set to override the host_index for a single
                            request; this effectively ignores the host_index
                            in the spec for a single request.
        :type _host_index: int, optional
        :return: Returns the result object.
        """ # noqa: E501

        _param = self._clean_messages_serialize(
            grant_id=grant_id,
            select=select,
            shared_from=shared_from,
            clean_messages_request=clean_messages_request,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "InlineObject33",
            '400': "Error2",
            '401': "Error9",
            '403': "Error11",
            '404': "Error10",
            '429': "Error6",
            '504': "Error1",
        }
        response_data = await self.api_client.call_api(
            *_param,
            _request_timeout=_request_timeout
        )
        await response_data.read()
        return self.api_client.response_deserialize(
            response_data=response_data,
            response_types_map=_response_types_map,
        )


    @validate_call
    async def clean_messages_without_preload_content(
        self,
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.")],
        select: Annotated[Optional[StrictStr], Field(description="Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.")] = None,
        shared_from: Annotated[Optional[StrictStr], Field(description="(Microsoft only) When provided, Nylas returns items that were shared from the specified email address. It also accepts grant ID. This parameter only accepts single email address or grant ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information.")] = None,
        clean_messages_request: Optional[CleanMessagesRequest] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> RESTResponseType:
        """Clean messages

        Removes extra information from structured messages.  **Note**: Nylas removes all extra information, such as HTML `script` and `style` tags, regardless of the configuration.  You can use the cleaned text to train AI and machine learning models with email data, pass email content to a large language model (LLM), or trigger automations.  Nylas cleans messages when you make the request, and doesn't cache or store the cleaned text. Nylas doesn't use your messages or the cleaned text to train models.

        :param grant_id: ID of the grant to access. Use `/me/` to refer to the grant associated with an access token. (required)
        :type grant_id: str
        :param select: Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.
        :type select: str
        :param shared_from: (Microsoft only) When provided, Nylas returns items that were shared from the specified email address. It also accepts grant ID. This parameter only accepts single email address or grant ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information.
        :type shared_from: str
        :param clean_messages_request:
        :type clean_messages_request: CleanMessagesRequest
        :param _request_timeout: timeout setting for this request. If one
                                 number provided, it will be total request
                                 timeout. It can also be a pair (tuple) of
                                 (connection, read) timeouts.
        :type _request_timeout: int, tuple(int, int), optional
        :param _request_auth: set to override the auth_settings for an a single
                              request; this effectively ignores the
                              authentication in the spec for a single request.
        :type _request_auth: dict, optional
        :param _content_type: force content-type for the request.
        :type _content_type: str, Optional
        :param _headers: set to override the headers for a single
                         request; this effectively ignores the headers
                         in the spec for a single request.
        :type _headers: dict, optional
        :param _host_index: set to override the host_index for a single
                            request; this effectively ignores the host_index
                            in the spec for a single request.
        :type _host_index: int, optional
        :return: Returns the result object.
        """ # noqa: E501

        _param = self._clean_messages_serialize(
            grant_id=grant_id,
            select=select,
            shared_from=shared_from,
            clean_messages_request=clean_messages_request,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "InlineObject33",
            '400': "Error2",
            '401': "Error9",
            '403': "Error11",
            '404': "Error10",
            '429': "Error6",
            '504': "Error1",
        }
        response_data = await self.api_client.call_api(
            *_param,
            _request_timeout=_request_timeout
        )
        return response_data.response


    @validate_call
    def clean_messages_sync(
        self,
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.")],
        select: Annotated[Optional[StrictStr], Field(description="Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.")] = None,
        shared_from: Annotated[Optional[StrictStr], Field(description="(Microsoft only) When provided, Nylas returns items that were shared from the specified email address. It also accepts grant ID. This parameter only accepts single email address or grant ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information.")] = None,
        clean_messages_request: Optional[CleanMessagesRequest] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> InlineObject33:
        """Clean messages (synchronous)

        Synchronous variant of :meth:`clean_messages`. It calls the asynchronous
        method and blocks until it completes.
        """ # noqa: E501
        return run_sync(
            self.clean_messages(
                grant_id=grant_id,
                select=select,
                shared_from=shared_from,
                clean_messages_request=clean_messages_request,
                _request_timeout=_request_timeout,
                _request_auth=_request_auth,
                _content_type=_content_type,
                _headers=_headers,
                _host_index=_host_index,
            )
        )


    @validate_call
    def clean_messages_sync_with_http_info(
        self,
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.")],
        select: Annotated[Optional[StrictStr], Field(description="Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.")] = None,
        shared_from: Annotated[Optional[StrictStr], Field(description="(Microsoft only) When provided, Nylas returns items that were shared from the specified email address. It also accepts grant ID. This parameter only accepts single email address or grant ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information.")] = None,
        clean_messages_request: Optional[CleanMessagesRequest] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> ApiResponse[InlineObject33]:
        """Clean messages (synchronous)

        Synchronous variant of :meth:`clean_messages_with_http_info`. It calls the
        asynchronous method and blocks until it completes.
        """ # noqa: E501
        return run_sync(
            self.clean_messages_with_http_info(
                grant_id=grant_id,
                select=select,
                shared_from=shared_from,
                clean_messages_request=clean_messages_request,
                _request_timeout=_request_timeout,
                _request_auth=_request_auth,
                _content_type=_content_type,
                _headers=_headers,
                _host_index=_host_index,
            )
        )


    @validate_call
    def clean_messages_sync_without_preload_content(
        self,
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.")],
        select: Annotated[Optional[StrictStr], Field(description="Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.")] = None,
        shared_from: Annotated[Optional[StrictStr], Field(description="(Microsoft only) When provided, Nylas returns items that were shared from the specified email address. It also accepts grant ID. This parameter only accepts single email address or grant ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information.")] = None,
        clean_messages_request: Optional[CleanMessagesRequest] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> RESTResponseType:
        """Clean messages (synchronous)

        Synchronous variant of :meth:`clean_messages_without_preload_content`. It calls
        the asynchronous method and blocks until it completes.
        """ # noqa: E501
        return run_sync(
            self.clean_messages_without_preload_content(
                grant_id=grant_id,
                select=select,
                shared_from=shared_from,
                clean_messages_request=clean_messages_request,
                _request_timeout=_request_timeout,
                _request_auth=_request_auth,
                _content_type=_content_type,
                _headers=_headers,
                _host_index=_host_index,
            )
        )


    def _clean_messages_serialize(
        self,
        grant_id,
        select,
        shared_from,
        clean_messages_request,
        _request_auth,
        _content_type,
        _headers,
        _host_index,
    ) -> RequestSerialized:

        _host = None

        _collection_formats: Dict[str, str] = {
        }

        _path_params: Dict[str, str] = {}
        _query_params: List[Tuple[str, str]] = []
        _header_params: Dict[str, Any] = self.api_client._merge_headers(_headers)
        _form_params: List[Tuple[str, str]] = []
        _files: Dict[
            str, Union[str, bytes, List[str], List[bytes], List[Tuple[str, bytes]]]
        ] = {}
        _body_params: Optional[bytes] = None

        # process the path parameters
        if grant_id is not None:
            _path_params['grant_id'] = grant_id
        # process the query parameters
        if select is not None:
            
            _query_params.append(('select', select))
            
        if shared_from is not None:
            
            _query_params.append(('shared_from', shared_from))
            
        # process the header parameters
        # process the form parameters
        # process the body parameter
        if clean_messages_request is not None:
            _body_params = clean_messages_request


        # set the HTTP header `Accept`
        if not any(key.lower() == 'accept' for key in _header_params):
            _header_params['Accept'] = self.api_client.select_header_accept(
                [
                    'application/json'
                ]
            )

        # set the HTTP header `Content-Type`
        if _content_type:
            self.api_client._set_header(_header_params, 'Content-Type', _content_type)
        else:
            _default_content_type = (
                self.api_client.select_header_content_type(
                    [
                        'application/json'
                    ]
                )
            )
            if _default_content_type is not None:
                self.api_client._set_header(_header_params, 'Content-Type', _default_content_type)

        # authentication setting
        _auth_settings: List[str] = [
            'ACCESS_TOKEN', 
            'NYLAS_API_KEY'
        ]

        return self.api_client.param_serialize(
            method='PUT',
            resource_path='/v3/grants/{grant_id}/messages/clean',
            path_params=_path_params,
            query_params=_query_params,
            header_params=_header_params,
            body=_body_params,
            post_params=_form_params,
            files=_files,
            auth_settings=_auth_settings,
            collection_formats=_collection_formats,
            _host=_host,
            _request_auth=_request_auth
        )




    @validate_call
    async def delete_a_scheduled_message(
        self,
        schedule_id: Annotated[StrictStr, Field(description="The ID of the send schedule you want to cancel.")],
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.")],
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> InlineObject36:
        """Cancel a scheduled message

        Cancels the send schedule for a scheduled message. You can use this endpoint up to 10 seconds before the message has reached its `send_at` time. If you make a `DELETE` request less than 10 seconds before the `send_at` time, Nylas cannot guarantee the schedule will be cancelled successfully.

        :param schedule_id: The ID of the send schedule you want to cancel. (required)
        :type schedule_id: str
        :param grant_id: ID of the grant to access. Use `/me/` to refer to the grant associated with an access token. (required)
        :type grant_id: str
        :param _request_timeout: timeout setting for this request. If one
                                 number provided, it will be total request
                                 timeout. It can also be a pair (tuple) of
                                 (connection, read) timeouts.
        :type _request_timeout: int, tuple(int, int), optional
        :param _request_auth: set to override the auth_settings for an a single
                              request; this effectively ignores the
                              authentication in the spec for a single request.
        :type _request_auth: dict, optional
        :param _content_type: force content-type for the request.
        :type _content_type: str, Optional
        :param _headers: set to override the headers for a single
                         request; this effectively ignores the headers
                         in the spec for a single request.
        :type _headers: dict, optional
        :param _host_index: set to override the host_index for a single
                            request; this effectively ignores the host_index
                            in the spec for a single request.
        :type _host_index: int, optional
        :return: Returns the result object.
        """ # noqa: E501

        _param = self._delete_a_scheduled_message_serialize(
            schedule_id=schedule_id,
            grant_id=grant_id,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '202': "InlineObject36",
            '401': "Error9",
            '403': "Error11",
            '404': "Error10",
        }
        response_data = await self.api_client.call_api(
            *_param,
            _request_timeout=_request_timeout
        )
        await response_data.read()
        return self.api_client.response_deserialize(
            response_data=response_data,
            response_types_map=_response_types_map,
        ).data


    @validate_call
    async def delete_a_scheduled_message_with_http_info(
        self,
        schedule_id: Annotated[StrictStr, Field(description="The ID of the send schedule you want to cancel.")],
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.")],
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> ApiResponse[InlineObject36]:
        """Cancel a scheduled message

        Cancels the send schedule for a scheduled message. You can use this endpoint up to 10 seconds before the message has reached its `send_at` time. If you make a `DELETE` request less than 10 seconds before the `send_at` time, Nylas cannot guarantee the schedule will be cancelled successfully.

        :param schedule_id: The ID of the send schedule you want to cancel. (required)
        :type schedule_id: str
        :param grant_id: ID of the grant to access. Use `/me/` to refer to the grant associated with an access token. (required)
        :type grant_id: str
        :param _request_timeout: timeout setting for this request. If one
                                 number provided, it will be total request
                                 timeout. It can also be a pair (tuple) of
                                 (connection, read) timeouts.
        :type _request_timeout: int, tuple(int, int), optional
        :param _request_auth: set to override the auth_settings for an a single
                              request; this effectively ignores the
                              authentication in the spec for a single request.
        :type _request_auth: dict, optional
        :param _content_type: force content-type for the request.
        :type _content_type: str, Optional
        :param _headers: set to override the headers for a single
                         request; this effectively ignores the headers
                         in the spec for a single request.
        :type _headers: dict, optional
        :param _host_index: set to override the host_index for a single
                            request; this effectively ignores the host_index
                            in the spec for a single request.
        :type _host_index: int, optional
        :return: Returns the result object.
        """ # noqa: E501

        _param = self._delete_a_scheduled_message_serialize(
            schedule_id=schedule_id,
            grant_id=grant_id,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '202': "InlineObject36",
            '401': "Error9",
            '403': "Error11",
            '404': "Error10",
        }
        response_data = await self.api_client.call_api(
            *_param,
            _request_timeout=_request_timeout
        )
        await response_data.read()
        return self.api_client.response_deserialize(
            response_data=response_data,
            response_types_map=_response_types_map,
        )


    @validate_call
    async def delete_a_scheduled_message_without_preload_content(
        self,
        schedule_id: Annotated[StrictStr, Field(description="The ID of the send schedule you want to cancel.")],
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.")],
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> RESTResponseType:
        """Cancel a scheduled message

        Cancels the send schedule for a scheduled message. You can use this endpoint up to 10 seconds before the message has reached its `send_at` time. If you make a `DELETE` request less than 10 seconds before the `send_at` time, Nylas cannot guarantee the schedule will be cancelled successfully.

        :param schedule_id: The ID of the send schedule you want to cancel. (required)
        :type schedule_id: str
        :param grant_id: ID of the grant to access. Use `/me/` to refer to the grant associated with an access token. (required)
        :type grant_id: str
        :param _request_timeout: timeout setting for this request. If one
                                 number provided, it will be total request
                                 timeout. It can also be a pair (tuple) of
                                 (connection, read) timeouts.
        :type _request_timeout: int, tuple(int, int), optional
        :param _request_auth: set to override the auth_settings for an a single
                              request; this effectively ignores the
                              authentication in the spec for a single request.
        :type _request_auth: dict, optional
        :param _content_type: force content-type for the request.
        :type _content_type: str, Optional
        :param _headers: set to override the headers for a single
                         request; this effectively ignores the headers
                         in the spec for a single request.
        :type _headers: dict, optional
        :param _host_index: set to override the host_index for a single
                            request; this effectively ignores the host_index
                            in the spec for a single request.
        :type _host_index: int, optional
        :return: Returns the result object.
        """ # noqa: E501

        _param = self._delete_a_scheduled_message_serialize(
            schedule_id=schedule_id,
            grant_id=grant_id,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '202': "InlineObject36",
            '401': "Error9",
            '403': "Error11",
            '404': "Error10",
        }
        response_data = await self.api_client.call_api(
            *_param,
            _request_timeout=_request_timeout
        )
        return response_data.response


    @validate_call
    def delete_a_scheduled_message_sync(
        self,
        schedule_id: Annotated[StrictStr, Field(description="The ID of the send schedule you want to cancel.")],
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.")],
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> InlineObject36:
        """Cancel a scheduled message (synchronous)

        Synchronous variant of :meth:`delete_a_scheduled_message`. It calls the asynchronous
        method and blocks until it completes.
        """ # noqa: E501
        return run_sync(
            self.delete_a_scheduled_message(
                schedule_id=schedule_id,
                grant_id=grant_id,
                _request_timeout=_request_timeout,
                _request_auth=_request_auth,
                _content_type=_content_type,
                _headers=_headers,
                _host_index=_host_index,
            )
        )


    @validate_call
    def delete_a_scheduled_message_sync_with_http_info(
        self,
        schedule_id: Annotated[StrictStr, Field(description="The ID of the send schedule you want to cancel.")],
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.")],
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> ApiResponse[InlineObject36]:
        """Cancel a scheduled message (synchronous)

        Synchronous variant of :meth:`delete_a_scheduled_message_with_http_info`. It calls the
        asynchronous method and blocks until it completes.
        """ # noqa: E501
        return run_sync(
            self.delete_a_scheduled_message_with_http_info(
                schedule_id=schedule_id,
                grant_id=grant_id,
                _request_timeout=_request_timeout,
                _request_auth=_request_auth,
                _content_type=_content_type,
                _headers=_headers,
                _host_index=_host_index,
            )
        )


    @validate_call
    def delete_a_scheduled_message_sync_without_preload_content(
        self,
        schedule_id: Annotated[StrictStr, Field(description="The ID of the send schedule you want to cancel.")],
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.")],
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> RESTResponseType:
        """Cancel a scheduled message (synchronous)

        Synchronous variant of :meth:`delete_a_scheduled_message_without_preload_content`. It calls
        the asynchronous method and blocks until it completes.
        """ # noqa: E501
        return run_sync(
            self.delete_a_scheduled_message_without_preload_content(
                schedule_id=schedule_id,
                grant_id=grant_id,
                _request_timeout=_request_timeout,
                _request_auth=_request_auth,
                _content_type=_content_type,
                _headers=_headers,
                _host_index=_host_index,
            )
        )


    def _delete_a_scheduled_message_serialize(
        self,
        schedule_id,
        grant_id,
        _request_auth,
        _content_type,
        _headers,
        _host_index,
    ) -> RequestSerialized:

        _host = None

        _collection_formats: Dict[str, str] = {
        }

        _path_params: Dict[str, str] = {}
        _query_params: List[Tuple[str, str]] = []
        _header_params: Dict[str, Any] = self.api_client._merge_headers(_headers)
        _form_params: List[Tuple[str, str]] = []
        _files: Dict[
            str, Union[str, bytes, List[str], List[bytes], List[Tuple[str, bytes]]]
        ] = {}
        _body_params: Optional[bytes] = None

        # process the path parameters
        if schedule_id is not None:
            _path_params['scheduleId'] = schedule_id
        if grant_id is not None:
            _path_params['grant_id'] = grant_id
        # process the query parameters
        # process the header parameters
        # process the form parameters
        # process the body parameter


        # set the HTTP header `Accept`
        if not any(key.lower() == 'accept' for key in _header_params):
            _header_params['Accept'] = self.api_client.select_header_accept(
                [
                    'application/json'
                ]
            )


        # authentication setting
        _auth_settings: List[str] = [
            'ACCESS_TOKEN', 
            'NYLAS_API_KEY'
        ]

        return self.api_client.param_serialize(
            method='DELETE',
            resource_path='/v3/grants/{grant_id}/messages/schedules/{scheduleId}',
            path_params=_path_params,
            query_params=_query_params,
            header_params=_header_params,
            body=_body_params,
            post_params=_form_params,
            files=_files,
            auth_settings=_auth_settings,
            collection_formats=_collection_formats,
            _host=_host,
            _request_auth=_request_auth
        )




    @validate_call
    async def delete_message(
        self,
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.")],
        message_id: Annotated[StrictStr, Field(description="ID of the message to access. We recommend you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`).")],
        hard_delete: Annotated[Optional[StrictBool], Field(description="When `true`, Nylas immediately deletes the specified message instead of sending it to the user's Trash folder. This operation is irreversible.  To use this query parameter, you need to turn on \"Enable hard delete\" in the [Nylas Dashboard](https://dashboard.nylas.com/?utm_source=docs&utm_content=docs-hard-delete) under **Customizations > API**.")] = None,
        shared_from: Annotated[Optional[StrictStr], Field(description="(Microsoft only) When provided, Nylas returns items that were shared from the specified email address. It also accepts grant ID. This parameter only accepts single email address or grant ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information.")] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> DeleteBookingsId200Response:
        """Delete a message

        Deletes the specified message. If `hard_delete` is not defined or is `false`, Nylas moves the message to the user's Trash folder.  If you set `hard_delete` to `true` and hard delete isn't enabled for your application in the Nylas Dashboard, Nylas returns a `403` error.

        :param grant_id: ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token. (required)
        :type grant_id: str
        :param message_id: ID of the message to access. We recommend you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`). (required)
        :type message_id: str
        :param hard_delete: When `true`, Nylas immediately deletes the specified message instead of sending it to the user's Trash folder. This operation is irreversible.  To use this query parameter, you need to turn on \"Enable hard delete\" in the [Nylas Dashboard](https://dashboard.nylas.com/?utm_source=docs&utm_content=docs-hard-delete) under **Customizations > API**.
        :type hard_delete: bool
        :param shared_from: (Microsoft only) When provided, Nylas returns items that were shared from the specified email address. It also accepts grant ID. This parameter only accepts single email address or grant ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information.
        :type shared_from: str
        :param _request_timeout: timeout setting for this request. If one
                                 number provided, it will be total request
                                 timeout. It can also be a pair (tuple) of
                                 (connection, read) timeouts.
        :type _request_timeout: int, tuple(int, int), optional
        :param _request_auth: set to override the auth_settings for an a single
                              request; this effectively ignores the
                              authentication in the spec for a single request.
        :type _request_auth: dict, optional
        :param _content_type: force content-type for the request.
        :type _content_type: str, Optional
        :param _headers: set to override the headers for a single
                         request; this effectively ignores the headers
                         in the spec for a single request.
        :type _headers: dict, optional
        :param _host_index: set to override the host_index for a single
                            request; this effectively ignores the host_index
                            in the spec for a single request.
        :type _host_index: int, optional
        :return: Returns the result object.
        """ # noqa: E501

        _param = self._delete_message_serialize(
            grant_id=grant_id,
            message_id=message_id,
            hard_delete=hard_delete,
            shared_from=shared_from,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "DeleteBookingsId200Response",
            '400': "Error2",
            '401': "Error9",
            '403': "Error11",
            '404': "Error10",
            '429': "Error6",
            '504': "Error1",
        }
        response_data = await self.api_client.call_api(
            *_param,
            _request_timeout=_request_timeout
        )
        await response_data.read()
        return self.api_client.response_deserialize(
            response_data=response_data,
            response_types_map=_response_types_map,
        ).data


    @validate_call
    async def delete_message_with_http_info(
        self,
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.")],
        message_id: Annotated[StrictStr, Field(description="ID of the message to access. We recommend you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`).")],
        hard_delete: Annotated[Optional[StrictBool], Field(description="When `true`, Nylas immediately deletes the specified message instead of sending it to the user's Trash folder. This operation is irreversible.  To use this query parameter, you need to turn on \"Enable hard delete\" in the [Nylas Dashboard](https://dashboard.nylas.com/?utm_source=docs&utm_content=docs-hard-delete) under **Customizations > API**.")] = None,
        shared_from: Annotated[Optional[StrictStr], Field(description="(Microsoft only) When provided, Nylas returns items that were shared from the specified email address. It also accepts grant ID. This parameter only accepts single email address or grant ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information.")] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> ApiResponse[DeleteBookingsId200Response]:
        """Delete a message

        Deletes the specified message. If `hard_delete` is not defined or is `false`, Nylas moves the message to the user's Trash folder.  If you set `hard_delete` to `true` and hard delete isn't enabled for your application in the Nylas Dashboard, Nylas returns a `403` error.

        :param grant_id: ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token. (required)
        :type grant_id: str
        :param message_id: ID of the message to access. We recommend you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`). (required)
        :type message_id: str
        :param hard_delete: When `true`, Nylas immediately deletes the specified message instead of sending it to the user's Trash folder. This operation is irreversible.  To use this query parameter, you need to turn on \"Enable hard delete\" in the [Nylas Dashboard](https://dashboard.nylas.com/?utm_source=docs&utm_content=docs-hard-delete) under **Customizations > API**.
        :type hard_delete: bool
        :param shared_from: (Microsoft only) When provided, Nylas returns items that were shared from the specified email address. It also accepts grant ID. This parameter only accepts single email address or grant ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information.
        :type shared_from: str
        :param _request_timeout: timeout setting for this request. If one
                                 number provided, it will be total request
                                 timeout. It can also be a pair (tuple) of
                                 (connection, read) timeouts.
        :type _request_timeout: int, tuple(int, int), optional
        :param _request_auth: set to override the auth_settings for an a single
                              request; this effectively ignores the
                              authentication in the spec for a single request.
        :type _request_auth: dict, optional
        :param _content_type: force content-type for the request.
        :type _content_type: str, Optional
        :param _headers: set to override the headers for a single
                         request; this effectively ignores the headers
                         in the spec for a single request.
        :type _headers: dict, optional
        :param _host_index: set to override the host_index for a single
                            request; this effectively ignores the host_index
                            in the spec for a single request.
        :type _host_index: int, optional
        :return: Returns the result object.
        """ # noqa: E501

        _param = self._delete_message_serialize(
            grant_id=grant_id,
            message_id=message_id,
            hard_delete=hard_delete,
            shared_from=shared_from,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "DeleteBookingsId200Response",
            '400': "Error2",
            '401': "Error9",
            '403': "Error11",
            '404': "Error10",
            '429': "Error6",
            '504': "Error1",
        }
        response_data = await self.api_client.call_api(
            *_param,
            _request_timeout=_request_timeout
        )
        await response_data.read()
        return self.api_client.response_deserialize(
            response_data=response_data,
            response_types_map=_response_types_map,
        )


    @validate_call
    async def delete_message_without_preload_content(
        self,
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.")],
        message_id: Annotated[StrictStr, Field(description="ID of the message to access. We recommend you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`).")],
        hard_delete: Annotated[Optional[StrictBool], Field(description="When `true`, Nylas immediately deletes the specified message instead of sending it to the user's Trash folder. This operation is irreversible.  To use this query parameter, you need to turn on \"Enable hard delete\" in the [Nylas Dashboard](https://dashboard.nylas.com/?utm_source=docs&utm_content=docs-hard-delete) under **Customizations > API**.")] = None,
        shared_from: Annotated[Optional[StrictStr], Field(description="(Microsoft only) When provided, Nylas returns items that were shared from the specified email address. It also accepts grant ID. This parameter only accepts single email address or grant ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information.")] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> RESTResponseType:
        """Delete a message

        Deletes the specified message. If `hard_delete` is not defined or is `false`, Nylas moves the message to the user's Trash folder.  If you set `hard_delete` to `true` and hard delete isn't enabled for your application in the Nylas Dashboard, Nylas returns a `403` error.

        :param grant_id: ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token. (required)
        :type grant_id: str
        :param message_id: ID of the message to access. We recommend you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`). (required)
        :type message_id: str
        :param hard_delete: When `true`, Nylas immediately deletes the specified message instead of sending it to the user's Trash folder. This operation is irreversible.  To use this query parameter, you need to turn on \"Enable hard delete\" in the [Nylas Dashboard](https://dashboard.nylas.com/?utm_source=docs&utm_content=docs-hard-delete) under **Customizations > API**.
        :type hard_delete: bool
        :param shared_from: (Microsoft only) When provided, Nylas returns items that were shared from the specified email address. It also accepts grant ID. This parameter only accepts single email address or grant ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information.
        :type shared_from: str
        :param _request_timeout: timeout setting for this request. If one
                                 number provided, it will be total request
                                 timeout. It can also be a pair (tuple) of
                                 (connection, read) timeouts.
        :type _request_timeout: int, tuple(int, int), optional
        :param _request_auth: set to override the auth_settings for an a single
                              request; this effectively ignores the
                              authentication in the spec for a single request.
        :type _request_auth: dict, optional
        :param _content_type: force content-type for the request.
        :type _content_type: str, Optional
        :param _headers: set to override the headers for a single
                         request; this effectively ignores the headers
                         in the spec for a single request.
        :type _headers: dict, optional
        :param _host_index: set to override the host_index for a single
                            request; this effectively ignores the host_index
                            in the spec for a single request.
        :type _host_index: int, optional
        :return: Returns the result object.
        """ # noqa: E501

        _param = self._delete_message_serialize(
            grant_id=grant_id,
            message_id=message_id,
            hard_delete=hard_delete,
            shared_from=shared_from,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "DeleteBookingsId200Response",
            '400': "Error2",
            '401': "Error9",
            '403': "Error11",
            '404': "Error10",
            '429': "Error6",
            '504': "Error1",
        }
        response_data = await self.api_client.call_api(
            *_param,
            _request_timeout=_request_timeout
        )
        return response_data.response


    @validate_call
    def delete_message_sync(
        self,
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.")],
        message_id: Annotated[StrictStr, Field(description="ID of the message to access. We recommend you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`).")],
        hard_delete: Annotated[Optional[StrictBool], Field(description="When `true`, Nylas immediately deletes the specified message instead of sending it to the user's Trash folder. This operation is irreversible.  To use this query parameter, you need to turn on \"Enable hard delete\" in the [Nylas Dashboard](https://dashboard.nylas.com/?utm_source=docs&utm_content=docs-hard-delete) under **Customizations > API**.")] = None,
        shared_from: Annotated[Optional[StrictStr], Field(description="(Microsoft only) When provided, Nylas returns items that were shared from the specified email address. It also accepts grant ID. This parameter only accepts single email address or grant ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information.")] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> DeleteBookingsId200Response:
        """Delete a message (synchronous)

        Synchronous variant of :meth:`delete_message`. It calls the asynchronous
        method and blocks until it completes.
        """ # noqa: E501
        return run_sync(
            self.delete_message(
                grant_id=grant_id,
                message_id=message_id,
                hard_delete=hard_delete,
                shared_from=shared_from,
                _request_timeout=_request_timeout,
                _request_auth=_request_auth,
                _content_type=_content_type,
                _headers=_headers,
                _host_index=_host_index,
            )
        )


    @validate_call
    def delete_message_sync_with_http_info(
        self,
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.")],
        message_id: Annotated[StrictStr, Field(description="ID of the message to access. We recommend you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`).")],
        hard_delete: Annotated[Optional[StrictBool], Field(description="When `true`, Nylas immediately deletes the specified message instead of sending it to the user's Trash folder. This operation is irreversible.  To use this query parameter, you need to turn on \"Enable hard delete\" in the [Nylas Dashboard](https://dashboard.nylas.com/?utm_source=docs&utm_content=docs-hard-delete) under **Customizations > API**.")] = None,
        shared_from: Annotated[Optional[StrictStr], Field(description="(Microsoft only) When provided, Nylas returns items that were shared from the specified email address. It also accepts grant ID. This parameter only accepts single email address or grant ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information.")] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> ApiResponse[DeleteBookingsId200Response]:
        """Delete a message (synchronous)

        Synchronous variant of :meth:`delete_message_with_http_info`. It calls the
        asynchronous method and blocks until it completes.
        """ # noqa: E501
        return run_sync(
            self.delete_message_with_http_info(
                grant_id=grant_id,
                message_id=message_id,
                hard_delete=hard_delete,
                shared_from=shared_from,
                _request_timeout=_request_timeout,
                _request_auth=_request_auth,
                _content_type=_content_type,
                _headers=_headers,
                _host_index=_host_index,
            )
        )


    @validate_call
    def delete_message_sync_without_preload_content(
        self,
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.")],
        message_id: Annotated[StrictStr, Field(description="ID of the message to access. We recommend you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`).")],
        hard_delete: Annotated[Optional[StrictBool], Field(description="When `true`, Nylas immediately deletes the specified message instead of sending it to the user's Trash folder. This operation is irreversible.  To use this query parameter, you need to turn on \"Enable hard delete\" in the [Nylas Dashboard](https://dashboard.nylas.com/?utm_source=docs&utm_content=docs-hard-delete) under **Customizations > API**.")] = None,
        shared_from: Annotated[Optional[StrictStr], Field(description="(Microsoft only) When provided, Nylas returns items that were shared from the specified email address. It also accepts grant ID. This parameter only accepts single email address or grant ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information.")] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> RESTResponseType:
        """Delete a message (synchronous)

        Synchronous variant of :meth:`delete_message_without_preload_content`. It calls
        the asynchronous method and blocks until it completes.
        """ # noqa: E501
        return run_sync(
            self.delete_message_without_preload_content(
                grant_id=grant_id,
                message_id=message_id,
                hard_delete=hard_delete,
                shared_from=shared_from,
                _request_timeout=_request_timeout,
                _request_auth=_request_auth,
                _content_type=_content_type,
                _headers=_headers,
                _host_index=_host_index,
            )
        )


    def _delete_message_serialize(
        self,
        grant_id,
        message_id,
        hard_delete,
        shared_from,
        _request_auth,
        _content_type,
        _headers,
        _host_index,
    ) -> RequestSerialized:

        _host = None

        _collection_formats: Dict[str, str] = {
        }

        _path_params: Dict[str, str] = {}
        _query_params: List[Tuple[str, str]] = []
        _header_params: Dict[str, Any] = self.api_client._merge_headers(_headers)
        _form_params: List[Tuple[str, str]] = []
        _files: Dict[
            str, Union[str, bytes, List[str], List[bytes], List[Tuple[str, bytes]]]
        ] = {}
        _body_params: Optional[bytes] = None

        # process the path parameters
        if grant_id is not None:
            _path_params['grant_id'] = grant_id
        if message_id is not None:
            _path_params['message_id'] = message_id
        # process the query parameters
        if hard_delete is not None:
            
            _query_params.append(('hard_delete', hard_delete))
            
        if shared_from is not None:
            
            _query_params.append(('shared_from', shared_from))
            
        # process the header parameters
        # process the form parameters
        # process the body parameter


        # set the HTTP header `Accept`
        if not any(key.lower() == 'accept' for key in _header_params):
            _header_params['Accept'] = self.api_client.select_header_accept(
                [
                    'application/json'
                ]
            )


        # authentication setting
        _auth_settings: List[str] = [
            'ACCESS_TOKEN', 
            'NYLAS_API_KEY'
        ]

        return self.api_client.param_serialize(
            method='DELETE',
            resource_path='/v3/grants/{grant_id}/messages/{message_id}',
            path_params=_path_params,
            query_params=_query_params,
            header_params=_header_params,
            body=_body_params,
            post_params=_form_params,
            files=_files,
            auth_settings=_auth_settings,
            collection_formats=_collection_formats,
            _host=_host,
            _request_auth=_request_auth
        )




    @validate_call
    async def get_messages(
        self,
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.")],
        any_email: Annotated[Optional[StrictStr], Field(description="Return messages that were sent to or received from this comma-separated list of email addresses (for example, `leyah@example.com,nyla@example.com`). Nylas returns messages that contain one of the specified email addresses in the To, From, CC, or BCC fields. You can specify up to 25 email addresses per request.")] = None,
        bcc: Annotated[Optional[StrictStr], Field(description="Return messages that include the specified email address in the BCC list. Because most SMTP gateways remove BCC information, Nylas usually returns messages sent from the current grant.  For Microsoft grants, Nylas sometimes doesn't return messages that satisfy the conditions of this query parameter. This is because of a limitation on the provider. Instead, you can use the `thread_id` to retrieve a specific conversation.")] = None,
        cc: Annotated[Optional[StrictStr], Field(description="Return messages that include the specified email address in the CC list.  For Microsoft grants, Nylas sometimes doesn't return messages that satisfy the conditions of this query parameter. This is because of a limitation on the provider. Instead, you can use the `thread_id` to retrieve a specific conversation.")] = None,
        fields: Annotated[Optional[StrictStr], Field(description="Return the specified data for each message.  - `standard`: Returns the standard message payload. - `include_headers`: Returns messages and their full set of headers. - `include_basic_headers`: Returns messages with only the three RFC threading headers   (`Message-ID`, `In-Reply-To`, `References`) in the `headers` array. Use this option when you   only need to track message identity and thread relationships — payload size is significantly   smaller than `include_headers`. - `include_tracking_options`: Returns messages and their [tracking settings](/docs/v3/email/message-tracking/). - `include_junk_reason`: (Agent Accounts only) Returns messages with the `junk_reason` object on   messages in the Junk folder. - `raw_mime`: Returns the `grant_id`, `object`, `id`, and `raw_mime` fields for each message.")] = None,
        var_from: Annotated[Optional[StrictStr], Field(description="Return messages sent from the specified email address. If you want to filter for messages sent from the current grant, use the `in` query parameter and specify the Sent folder instead.  For Microsoft grants, Nylas sometimes doesn't return messages that satisfy the conditions of this query parameter. This is because of a limitation on the provider. Instead, you can use the `thread_id` to retrieve a specific conversation.")] = None,
        has_attachment: Annotated[Optional[StrictBool], Field(description="When `true`, Nylas returns messages that include attachments.")] = None,
        var_in: Annotated[Optional[StrictStr], Field(description="Return messages in the specified folder or label, by folder ID. Required when using `shared_from` or `query_imap`.")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=200, strict=True)]], Field(description="The maximum number of objects to return. See [Pagination](/docs/reference/api/#pagination) for more information.")] = None,
        metadata_pair: Annotated[Optional[StrictStr], Field(description="Pass one indexed metadata key/value pair (for example, `?metadata_pair=key1:value`) to search for objects. The key must be `key1`, `key2`, `key3`, `key4`, or `key5`. See [Metadata](/docs/reference/api/#metadata) for more information.")] = None,
        modified_after: Annotated[Optional[StrictInt], Field(description="(EWS only) Return messages modified after the specified time, in seconds using the Unix timestamp format.")] = None,
        modified_before: Annotated[Optional[StrictInt], Field(description="(EWS only) Return messages modified before the specified time, in seconds using the Unix timestamp format.")] = None,
        order_direction: Annotated[Optional[StrictStr], Field(description="Use with `metadata_pair` only. Orders the results by when metadata was first set on each message. `asc` returns the oldest first and `desc` returns the newest first. Pass the same value with `page_token` on every page.")] = None,
        page_token: Annotated[Optional[StrictStr], Field(description="An identifier that specifies which page of data to return. You can get this value from the `next_cursor` response field. See [Pagination](/docs/reference/api/#pagination) for more information.")] = None,
        query_imap: Annotated[Optional[StrictBool], Field(description="(IMAP, Yahoo, and iCloud only) When `true`, Nylas queries the IMAP server directly instead of the Nylas database. You also need to set the `in` query parameter in your request so Nylas knows which folder to query.")] = None,
        received_after: Annotated[Optional[StrictInt], Field(description="Return messages received after the specified time, in seconds using the Unix timestamp format.")] = None,
        received_before: Annotated[Optional[StrictInt], Field(description="Return messages received before the specified time, in seconds using the Unix timestamp format.")] = None,
        search_query_native: Annotated[Optional[StrictStr], Field(description="Specify a URL-encoded search query. Connected providers use their provider-specific syntax, while Nylas Agent Accounts use Nylas full-text search syntax. The query parameters that you can use alongside `search_query_native` depend on the provider:  - **Google**: `in`, `limit`, and `page_token` - **Microsoft**: `in`, `limit`, and `page_token` - **IMAP/Yahoo/iCloud**: Any parameter - **EWS**: Any parameter _except_ `thread_id` - **Nylas Agent Accounts**: Any other parameter supported for Agent Accounts by this endpoint  For an overview of searching messages and threads with `search_query_native` across providers, see [Searching with Nylas](/docs/dev-guide/best-practices/search/#search-messages-and-threads-using-search_query_native). If you're using a Nylas Agent Account, see [Email search for Agent Accounts](/docs/v3/agent-accounts/email-search/) for the complete Nylas search syntax, examples, and limits.")] = None,
        select: Annotated[Optional[StrictStr], Field(description="Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.")] = None,
        shared_from: Annotated[Optional[StrictStr], Field(description="(Microsoft only) When provided, Nylas returns items that were shared from the specified email address. It also accepts grant ID. This parameter only accepts single email address or grant ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information.")] = None,
        starred: Annotated[Optional[StrictBool], Field(description="When `true`, Nylas returns starred messages.  EWS only supports starred messages on Microsoft Exchange 2010 or later.")] = None,
        subject: Annotated[Optional[StrictStr], Field(description="Return messages with a matching subject. This filter is case-sensitive and returns partial matches.")] = None,
        thread_id: Annotated[Optional[StrictStr], Field(description="Return messages in the specified thread.")] = None,
        to: Annotated[Optional[StrictStr], Field(description="Return messages sent to the specified email address.  For Microsoft grants, Nylas sometimes doesn't return messages that satisfy the conditions of this query parameter. This is because of a limitation on the provider. Instead, you can use the `thread_id` to retrieve a specific conversation.")] = None,
        unread: Annotated[Optional[StrictBool], Field(description="When `true`, Nylas returns unread messages.")] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> InlineObject31:
        """Return all Messages

        Returns all messages using [standard pagination](/docs/reference/api/#pagination).  <div id=\"admonition-warning\"> ⚠️ <b>Your users receive a large number of messages</b>. If you encounter <a href=\"/docs/api/errors/400-response/\"><code>429</code> errors</a> or provider <a href=\"/docs/dev-guide/platform/rate-limits/\">rate limits</a> when listing messages, Nylas recommends you set the <code>limit</code> parameter to 20 and add <a href=\"#query-parameters\">query parameters</a> to your request to limit the results.</div>

        :param grant_id: ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token. (required)
        :type grant_id: str
        :param any_email: Return messages that were sent to or received from this comma-separated list of email addresses (for example, `leyah@example.com,nyla@example.com`). Nylas returns messages that contain one of the specified email addresses in the To, From, CC, or BCC fields. You can specify up to 25 email addresses per request.
        :type any_email: str
        :param bcc: Return messages that include the specified email address in the BCC list. Because most SMTP gateways remove BCC information, Nylas usually returns messages sent from the current grant.  For Microsoft grants, Nylas sometimes doesn't return messages that satisfy the conditions of this query parameter. This is because of a limitation on the provider. Instead, you can use the `thread_id` to retrieve a specific conversation.
        :type bcc: str
        :param cc: Return messages that include the specified email address in the CC list.  For Microsoft grants, Nylas sometimes doesn't return messages that satisfy the conditions of this query parameter. This is because of a limitation on the provider. Instead, you can use the `thread_id` to retrieve a specific conversation.
        :type cc: str
        :param fields: Return the specified data for each message.  - `standard`: Returns the standard message payload. - `include_headers`: Returns messages and their full set of headers. - `include_basic_headers`: Returns messages with only the three RFC threading headers   (`Message-ID`, `In-Reply-To`, `References`) in the `headers` array. Use this option when you   only need to track message identity and thread relationships — payload size is significantly   smaller than `include_headers`. - `include_tracking_options`: Returns messages and their [tracking settings](/docs/v3/email/message-tracking/). - `include_junk_reason`: (Agent Accounts only) Returns messages with the `junk_reason` object on   messages in the Junk folder. - `raw_mime`: Returns the `grant_id`, `object`, `id`, and `raw_mime` fields for each message.
        :type fields: str
        :param var_from: Return messages sent from the specified email address. If you want to filter for messages sent from the current grant, use the `in` query parameter and specify the Sent folder instead.  For Microsoft grants, Nylas sometimes doesn't return messages that satisfy the conditions of this query parameter. This is because of a limitation on the provider. Instead, you can use the `thread_id` to retrieve a specific conversation.
        :type var_from: str
        :param has_attachment: When `true`, Nylas returns messages that include attachments.
        :type has_attachment: bool
        :param var_in: Return messages in the specified folder or label, by folder ID. Required when using `shared_from` or `query_imap`.
        :type var_in: str
        :param limit: The maximum number of objects to return. See [Pagination](/docs/reference/api/#pagination) for more information.
        :type limit: int
        :param metadata_pair: Pass one indexed metadata key/value pair (for example, `?metadata_pair=key1:value`) to search for objects. The key must be `key1`, `key2`, `key3`, `key4`, or `key5`. See [Metadata](/docs/reference/api/#metadata) for more information.
        :type metadata_pair: str
        :param modified_after: (EWS only) Return messages modified after the specified time, in seconds using the Unix timestamp format.
        :type modified_after: int
        :param modified_before: (EWS only) Return messages modified before the specified time, in seconds using the Unix timestamp format.
        :type modified_before: int
        :param order_direction: Use with `metadata_pair` only. Orders the results by when metadata was first set on each message. `asc` returns the oldest first and `desc` returns the newest first. Pass the same value with `page_token` on every page.
        :type order_direction: str
        :param page_token: An identifier that specifies which page of data to return. You can get this value from the `next_cursor` response field. See [Pagination](/docs/reference/api/#pagination) for more information.
        :type page_token: str
        :param query_imap: (IMAP, Yahoo, and iCloud only) When `true`, Nylas queries the IMAP server directly instead of the Nylas database. You also need to set the `in` query parameter in your request so Nylas knows which folder to query.
        :type query_imap: bool
        :param received_after: Return messages received after the specified time, in seconds using the Unix timestamp format.
        :type received_after: int
        :param received_before: Return messages received before the specified time, in seconds using the Unix timestamp format.
        :type received_before: int
        :param search_query_native: Specify a URL-encoded search query. Connected providers use their provider-specific syntax, while Nylas Agent Accounts use Nylas full-text search syntax. The query parameters that you can use alongside `search_query_native` depend on the provider:  - **Google**: `in`, `limit`, and `page_token` - **Microsoft**: `in`, `limit`, and `page_token` - **IMAP/Yahoo/iCloud**: Any parameter - **EWS**: Any parameter _except_ `thread_id` - **Nylas Agent Accounts**: Any other parameter supported for Agent Accounts by this endpoint  For an overview of searching messages and threads with `search_query_native` across providers, see [Searching with Nylas](/docs/dev-guide/best-practices/search/#search-messages-and-threads-using-search_query_native). If you're using a Nylas Agent Account, see [Email search for Agent Accounts](/docs/v3/agent-accounts/email-search/) for the complete Nylas search syntax, examples, and limits.
        :type search_query_native: str
        :param select: Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.
        :type select: str
        :param shared_from: (Microsoft only) When provided, Nylas returns items that were shared from the specified email address. It also accepts grant ID. This parameter only accepts single email address or grant ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information.
        :type shared_from: str
        :param starred: When `true`, Nylas returns starred messages.  EWS only supports starred messages on Microsoft Exchange 2010 or later.
        :type starred: bool
        :param subject: Return messages with a matching subject. This filter is case-sensitive and returns partial matches.
        :type subject: str
        :param thread_id: Return messages in the specified thread.
        :type thread_id: str
        :param to: Return messages sent to the specified email address.  For Microsoft grants, Nylas sometimes doesn't return messages that satisfy the conditions of this query parameter. This is because of a limitation on the provider. Instead, you can use the `thread_id` to retrieve a specific conversation.
        :type to: str
        :param unread: When `true`, Nylas returns unread messages.
        :type unread: bool
        :param _request_timeout: timeout setting for this request. If one
                                 number provided, it will be total request
                                 timeout. It can also be a pair (tuple) of
                                 (connection, read) timeouts.
        :type _request_timeout: int, tuple(int, int), optional
        :param _request_auth: set to override the auth_settings for an a single
                              request; this effectively ignores the
                              authentication in the spec for a single request.
        :type _request_auth: dict, optional
        :param _content_type: force content-type for the request.
        :type _content_type: str, Optional
        :param _headers: set to override the headers for a single
                         request; this effectively ignores the headers
                         in the spec for a single request.
        :type _headers: dict, optional
        :param _host_index: set to override the host_index for a single
                            request; this effectively ignores the host_index
                            in the spec for a single request.
        :type _host_index: int, optional
        :return: Returns the result object.
        """ # noqa: E501

        _param = self._get_messages_serialize(
            grant_id=grant_id,
            any_email=any_email,
            bcc=bcc,
            cc=cc,
            fields=fields,
            var_from=var_from,
            has_attachment=has_attachment,
            var_in=var_in,
            limit=limit,
            metadata_pair=metadata_pair,
            modified_after=modified_after,
            modified_before=modified_before,
            order_direction=order_direction,
            page_token=page_token,
            query_imap=query_imap,
            received_after=received_after,
            received_before=received_before,
            search_query_native=search_query_native,
            select=select,
            shared_from=shared_from,
            starred=starred,
            subject=subject,
            thread_id=thread_id,
            to=to,
            unread=unread,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "InlineObject31",
            '400': "Error2",
            '401': "Error9",
            '403': "Error11",
            '404': "Error10",
            '429': "Error6",
            '504': "Error1",
        }
        response_data = await self.api_client.call_api(
            *_param,
            _request_timeout=_request_timeout
        )
        await response_data.read()
        return self.api_client.response_deserialize(
            response_data=response_data,
            response_types_map=_response_types_map,
        ).data


    @validate_call
    async def get_messages_with_http_info(
        self,
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.")],
        any_email: Annotated[Optional[StrictStr], Field(description="Return messages that were sent to or received from this comma-separated list of email addresses (for example, `leyah@example.com,nyla@example.com`). Nylas returns messages that contain one of the specified email addresses in the To, From, CC, or BCC fields. You can specify up to 25 email addresses per request.")] = None,
        bcc: Annotated[Optional[StrictStr], Field(description="Return messages that include the specified email address in the BCC list. Because most SMTP gateways remove BCC information, Nylas usually returns messages sent from the current grant.  For Microsoft grants, Nylas sometimes doesn't return messages that satisfy the conditions of this query parameter. This is because of a limitation on the provider. Instead, you can use the `thread_id` to retrieve a specific conversation.")] = None,
        cc: Annotated[Optional[StrictStr], Field(description="Return messages that include the specified email address in the CC list.  For Microsoft grants, Nylas sometimes doesn't return messages that satisfy the conditions of this query parameter. This is because of a limitation on the provider. Instead, you can use the `thread_id` to retrieve a specific conversation.")] = None,
        fields: Annotated[Optional[StrictStr], Field(description="Return the specified data for each message.  - `standard`: Returns the standard message payload. - `include_headers`: Returns messages and their full set of headers. - `include_basic_headers`: Returns messages with only the three RFC threading headers   (`Message-ID`, `In-Reply-To`, `References`) in the `headers` array. Use this option when you   only need to track message identity and thread relationships — payload size is significantly   smaller than `include_headers`. - `include_tracking_options`: Returns messages and their [tracking settings](/docs/v3/email/message-tracking/). - `include_junk_reason`: (Agent Accounts only) Returns messages with the `junk_reason` object on   messages in the Junk folder. - `raw_mime`: Returns the `grant_id`, `object`, `id`, and `raw_mime` fields for each message.")] = None,
        var_from: Annotated[Optional[StrictStr], Field(description="Return messages sent from the specified email address. If you want to filter for messages sent from the current grant, use the `in` query parameter and specify the Sent folder instead.  For Microsoft grants, Nylas sometimes doesn't return messages that satisfy the conditions of this query parameter. This is because of a limitation on the provider. Instead, you can use the `thread_id` to retrieve a specific conversation.")] = None,
        has_attachment: Annotated[Optional[StrictBool], Field(description="When `true`, Nylas returns messages that include attachments.")] = None,
        var_in: Annotated[Optional[StrictStr], Field(description="Return messages in the specified folder or label, by folder ID. Required when using `shared_from` or `query_imap`.")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=200, strict=True)]], Field(description="The maximum number of objects to return. See [Pagination](/docs/reference/api/#pagination) for more information.")] = None,
        metadata_pair: Annotated[Optional[StrictStr], Field(description="Pass one indexed metadata key/value pair (for example, `?metadata_pair=key1:value`) to search for objects. The key must be `key1`, `key2`, `key3`, `key4`, or `key5`. See [Metadata](/docs/reference/api/#metadata) for more information.")] = None,
        modified_after: Annotated[Optional[StrictInt], Field(description="(EWS only) Return messages modified after the specified time, in seconds using the Unix timestamp format.")] = None,
        modified_before: Annotated[Optional[StrictInt], Field(description="(EWS only) Return messages modified before the specified time, in seconds using the Unix timestamp format.")] = None,
        order_direction: Annotated[Optional[StrictStr], Field(description="Use with `metadata_pair` only. Orders the results by when metadata was first set on each message. `asc` returns the oldest first and `desc` returns the newest first. Pass the same value with `page_token` on every page.")] = None,
        page_token: Annotated[Optional[StrictStr], Field(description="An identifier that specifies which page of data to return. You can get this value from the `next_cursor` response field. See [Pagination](/docs/reference/api/#pagination) for more information.")] = None,
        query_imap: Annotated[Optional[StrictBool], Field(description="(IMAP, Yahoo, and iCloud only) When `true`, Nylas queries the IMAP server directly instead of the Nylas database. You also need to set the `in` query parameter in your request so Nylas knows which folder to query.")] = None,
        received_after: Annotated[Optional[StrictInt], Field(description="Return messages received after the specified time, in seconds using the Unix timestamp format.")] = None,
        received_before: Annotated[Optional[StrictInt], Field(description="Return messages received before the specified time, in seconds using the Unix timestamp format.")] = None,
        search_query_native: Annotated[Optional[StrictStr], Field(description="Specify a URL-encoded search query. Connected providers use their provider-specific syntax, while Nylas Agent Accounts use Nylas full-text search syntax. The query parameters that you can use alongside `search_query_native` depend on the provider:  - **Google**: `in`, `limit`, and `page_token` - **Microsoft**: `in`, `limit`, and `page_token` - **IMAP/Yahoo/iCloud**: Any parameter - **EWS**: Any parameter _except_ `thread_id` - **Nylas Agent Accounts**: Any other parameter supported for Agent Accounts by this endpoint  For an overview of searching messages and threads with `search_query_native` across providers, see [Searching with Nylas](/docs/dev-guide/best-practices/search/#search-messages-and-threads-using-search_query_native). If you're using a Nylas Agent Account, see [Email search for Agent Accounts](/docs/v3/agent-accounts/email-search/) for the complete Nylas search syntax, examples, and limits.")] = None,
        select: Annotated[Optional[StrictStr], Field(description="Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.")] = None,
        shared_from: Annotated[Optional[StrictStr], Field(description="(Microsoft only) When provided, Nylas returns items that were shared from the specified email address. It also accepts grant ID. This parameter only accepts single email address or grant ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information.")] = None,
        starred: Annotated[Optional[StrictBool], Field(description="When `true`, Nylas returns starred messages.  EWS only supports starred messages on Microsoft Exchange 2010 or later.")] = None,
        subject: Annotated[Optional[StrictStr], Field(description="Return messages with a matching subject. This filter is case-sensitive and returns partial matches.")] = None,
        thread_id: Annotated[Optional[StrictStr], Field(description="Return messages in the specified thread.")] = None,
        to: Annotated[Optional[StrictStr], Field(description="Return messages sent to the specified email address.  For Microsoft grants, Nylas sometimes doesn't return messages that satisfy the conditions of this query parameter. This is because of a limitation on the provider. Instead, you can use the `thread_id` to retrieve a specific conversation.")] = None,
        unread: Annotated[Optional[StrictBool], Field(description="When `true`, Nylas returns unread messages.")] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> ApiResponse[InlineObject31]:
        """Return all Messages

        Returns all messages using [standard pagination](/docs/reference/api/#pagination).  <div id=\"admonition-warning\"> ⚠️ <b>Your users receive a large number of messages</b>. If you encounter <a href=\"/docs/api/errors/400-response/\"><code>429</code> errors</a> or provider <a href=\"/docs/dev-guide/platform/rate-limits/\">rate limits</a> when listing messages, Nylas recommends you set the <code>limit</code> parameter to 20 and add <a href=\"#query-parameters\">query parameters</a> to your request to limit the results.</div>

        :param grant_id: ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token. (required)
        :type grant_id: str
        :param any_email: Return messages that were sent to or received from this comma-separated list of email addresses (for example, `leyah@example.com,nyla@example.com`). Nylas returns messages that contain one of the specified email addresses in the To, From, CC, or BCC fields. You can specify up to 25 email addresses per request.
        :type any_email: str
        :param bcc: Return messages that include the specified email address in the BCC list. Because most SMTP gateways remove BCC information, Nylas usually returns messages sent from the current grant.  For Microsoft grants, Nylas sometimes doesn't return messages that satisfy the conditions of this query parameter. This is because of a limitation on the provider. Instead, you can use the `thread_id` to retrieve a specific conversation.
        :type bcc: str
        :param cc: Return messages that include the specified email address in the CC list.  For Microsoft grants, Nylas sometimes doesn't return messages that satisfy the conditions of this query parameter. This is because of a limitation on the provider. Instead, you can use the `thread_id` to retrieve a specific conversation.
        :type cc: str
        :param fields: Return the specified data for each message.  - `standard`: Returns the standard message payload. - `include_headers`: Returns messages and their full set of headers. - `include_basic_headers`: Returns messages with only the three RFC threading headers   (`Message-ID`, `In-Reply-To`, `References`) in the `headers` array. Use this option when you   only need to track message identity and thread relationships — payload size is significantly   smaller than `include_headers`. - `include_tracking_options`: Returns messages and their [tracking settings](/docs/v3/email/message-tracking/). - `include_junk_reason`: (Agent Accounts only) Returns messages with the `junk_reason` object on   messages in the Junk folder. - `raw_mime`: Returns the `grant_id`, `object`, `id`, and `raw_mime` fields for each message.
        :type fields: str
        :param var_from: Return messages sent from the specified email address. If you want to filter for messages sent from the current grant, use the `in` query parameter and specify the Sent folder instead.  For Microsoft grants, Nylas sometimes doesn't return messages that satisfy the conditions of this query parameter. This is because of a limitation on the provider. Instead, you can use the `thread_id` to retrieve a specific conversation.
        :type var_from: str
        :param has_attachment: When `true`, Nylas returns messages that include attachments.
        :type has_attachment: bool
        :param var_in: Return messages in the specified folder or label, by folder ID. Required when using `shared_from` or `query_imap`.
        :type var_in: str
        :param limit: The maximum number of objects to return. See [Pagination](/docs/reference/api/#pagination) for more information.
        :type limit: int
        :param metadata_pair: Pass one indexed metadata key/value pair (for example, `?metadata_pair=key1:value`) to search for objects. The key must be `key1`, `key2`, `key3`, `key4`, or `key5`. See [Metadata](/docs/reference/api/#metadata) for more information.
        :type metadata_pair: str
        :param modified_after: (EWS only) Return messages modified after the specified time, in seconds using the Unix timestamp format.
        :type modified_after: int
        :param modified_before: (EWS only) Return messages modified before the specified time, in seconds using the Unix timestamp format.
        :type modified_before: int
        :param order_direction: Use with `metadata_pair` only. Orders the results by when metadata was first set on each message. `asc` returns the oldest first and `desc` returns the newest first. Pass the same value with `page_token` on every page.
        :type order_direction: str
        :param page_token: An identifier that specifies which page of data to return. You can get this value from the `next_cursor` response field. See [Pagination](/docs/reference/api/#pagination) for more information.
        :type page_token: str
        :param query_imap: (IMAP, Yahoo, and iCloud only) When `true`, Nylas queries the IMAP server directly instead of the Nylas database. You also need to set the `in` query parameter in your request so Nylas knows which folder to query.
        :type query_imap: bool
        :param received_after: Return messages received after the specified time, in seconds using the Unix timestamp format.
        :type received_after: int
        :param received_before: Return messages received before the specified time, in seconds using the Unix timestamp format.
        :type received_before: int
        :param search_query_native: Specify a URL-encoded search query. Connected providers use their provider-specific syntax, while Nylas Agent Accounts use Nylas full-text search syntax. The query parameters that you can use alongside `search_query_native` depend on the provider:  - **Google**: `in`, `limit`, and `page_token` - **Microsoft**: `in`, `limit`, and `page_token` - **IMAP/Yahoo/iCloud**: Any parameter - **EWS**: Any parameter _except_ `thread_id` - **Nylas Agent Accounts**: Any other parameter supported for Agent Accounts by this endpoint  For an overview of searching messages and threads with `search_query_native` across providers, see [Searching with Nylas](/docs/dev-guide/best-practices/search/#search-messages-and-threads-using-search_query_native). If you're using a Nylas Agent Account, see [Email search for Agent Accounts](/docs/v3/agent-accounts/email-search/) for the complete Nylas search syntax, examples, and limits.
        :type search_query_native: str
        :param select: Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.
        :type select: str
        :param shared_from: (Microsoft only) When provided, Nylas returns items that were shared from the specified email address. It also accepts grant ID. This parameter only accepts single email address or grant ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information.
        :type shared_from: str
        :param starred: When `true`, Nylas returns starred messages.  EWS only supports starred messages on Microsoft Exchange 2010 or later.
        :type starred: bool
        :param subject: Return messages with a matching subject. This filter is case-sensitive and returns partial matches.
        :type subject: str
        :param thread_id: Return messages in the specified thread.
        :type thread_id: str
        :param to: Return messages sent to the specified email address.  For Microsoft grants, Nylas sometimes doesn't return messages that satisfy the conditions of this query parameter. This is because of a limitation on the provider. Instead, you can use the `thread_id` to retrieve a specific conversation.
        :type to: str
        :param unread: When `true`, Nylas returns unread messages.
        :type unread: bool
        :param _request_timeout: timeout setting for this request. If one
                                 number provided, it will be total request
                                 timeout. It can also be a pair (tuple) of
                                 (connection, read) timeouts.
        :type _request_timeout: int, tuple(int, int), optional
        :param _request_auth: set to override the auth_settings for an a single
                              request; this effectively ignores the
                              authentication in the spec for a single request.
        :type _request_auth: dict, optional
        :param _content_type: force content-type for the request.
        :type _content_type: str, Optional
        :param _headers: set to override the headers for a single
                         request; this effectively ignores the headers
                         in the spec for a single request.
        :type _headers: dict, optional
        :param _host_index: set to override the host_index for a single
                            request; this effectively ignores the host_index
                            in the spec for a single request.
        :type _host_index: int, optional
        :return: Returns the result object.
        """ # noqa: E501

        _param = self._get_messages_serialize(
            grant_id=grant_id,
            any_email=any_email,
            bcc=bcc,
            cc=cc,
            fields=fields,
            var_from=var_from,
            has_attachment=has_attachment,
            var_in=var_in,
            limit=limit,
            metadata_pair=metadata_pair,
            modified_after=modified_after,
            modified_before=modified_before,
            order_direction=order_direction,
            page_token=page_token,
            query_imap=query_imap,
            received_after=received_after,
            received_before=received_before,
            search_query_native=search_query_native,
            select=select,
            shared_from=shared_from,
            starred=starred,
            subject=subject,
            thread_id=thread_id,
            to=to,
            unread=unread,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "InlineObject31",
            '400': "Error2",
            '401': "Error9",
            '403': "Error11",
            '404': "Error10",
            '429': "Error6",
            '504': "Error1",
        }
        response_data = await self.api_client.call_api(
            *_param,
            _request_timeout=_request_timeout
        )
        await response_data.read()
        return self.api_client.response_deserialize(
            response_data=response_data,
            response_types_map=_response_types_map,
        )


    @validate_call
    async def get_messages_without_preload_content(
        self,
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.")],
        any_email: Annotated[Optional[StrictStr], Field(description="Return messages that were sent to or received from this comma-separated list of email addresses (for example, `leyah@example.com,nyla@example.com`). Nylas returns messages that contain one of the specified email addresses in the To, From, CC, or BCC fields. You can specify up to 25 email addresses per request.")] = None,
        bcc: Annotated[Optional[StrictStr], Field(description="Return messages that include the specified email address in the BCC list. Because most SMTP gateways remove BCC information, Nylas usually returns messages sent from the current grant.  For Microsoft grants, Nylas sometimes doesn't return messages that satisfy the conditions of this query parameter. This is because of a limitation on the provider. Instead, you can use the `thread_id` to retrieve a specific conversation.")] = None,
        cc: Annotated[Optional[StrictStr], Field(description="Return messages that include the specified email address in the CC list.  For Microsoft grants, Nylas sometimes doesn't return messages that satisfy the conditions of this query parameter. This is because of a limitation on the provider. Instead, you can use the `thread_id` to retrieve a specific conversation.")] = None,
        fields: Annotated[Optional[StrictStr], Field(description="Return the specified data for each message.  - `standard`: Returns the standard message payload. - `include_headers`: Returns messages and their full set of headers. - `include_basic_headers`: Returns messages with only the three RFC threading headers   (`Message-ID`, `In-Reply-To`, `References`) in the `headers` array. Use this option when you   only need to track message identity and thread relationships — payload size is significantly   smaller than `include_headers`. - `include_tracking_options`: Returns messages and their [tracking settings](/docs/v3/email/message-tracking/). - `include_junk_reason`: (Agent Accounts only) Returns messages with the `junk_reason` object on   messages in the Junk folder. - `raw_mime`: Returns the `grant_id`, `object`, `id`, and `raw_mime` fields for each message.")] = None,
        var_from: Annotated[Optional[StrictStr], Field(description="Return messages sent from the specified email address. If you want to filter for messages sent from the current grant, use the `in` query parameter and specify the Sent folder instead.  For Microsoft grants, Nylas sometimes doesn't return messages that satisfy the conditions of this query parameter. This is because of a limitation on the provider. Instead, you can use the `thread_id` to retrieve a specific conversation.")] = None,
        has_attachment: Annotated[Optional[StrictBool], Field(description="When `true`, Nylas returns messages that include attachments.")] = None,
        var_in: Annotated[Optional[StrictStr], Field(description="Return messages in the specified folder or label, by folder ID. Required when using `shared_from` or `query_imap`.")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=200, strict=True)]], Field(description="The maximum number of objects to return. See [Pagination](/docs/reference/api/#pagination) for more information.")] = None,
        metadata_pair: Annotated[Optional[StrictStr], Field(description="Pass one indexed metadata key/value pair (for example, `?metadata_pair=key1:value`) to search for objects. The key must be `key1`, `key2`, `key3`, `key4`, or `key5`. See [Metadata](/docs/reference/api/#metadata) for more information.")] = None,
        modified_after: Annotated[Optional[StrictInt], Field(description="(EWS only) Return messages modified after the specified time, in seconds using the Unix timestamp format.")] = None,
        modified_before: Annotated[Optional[StrictInt], Field(description="(EWS only) Return messages modified before the specified time, in seconds using the Unix timestamp format.")] = None,
        order_direction: Annotated[Optional[StrictStr], Field(description="Use with `metadata_pair` only. Orders the results by when metadata was first set on each message. `asc` returns the oldest first and `desc` returns the newest first. Pass the same value with `page_token` on every page.")] = None,
        page_token: Annotated[Optional[StrictStr], Field(description="An identifier that specifies which page of data to return. You can get this value from the `next_cursor` response field. See [Pagination](/docs/reference/api/#pagination) for more information.")] = None,
        query_imap: Annotated[Optional[StrictBool], Field(description="(IMAP, Yahoo, and iCloud only) When `true`, Nylas queries the IMAP server directly instead of the Nylas database. You also need to set the `in` query parameter in your request so Nylas knows which folder to query.")] = None,
        received_after: Annotated[Optional[StrictInt], Field(description="Return messages received after the specified time, in seconds using the Unix timestamp format.")] = None,
        received_before: Annotated[Optional[StrictInt], Field(description="Return messages received before the specified time, in seconds using the Unix timestamp format.")] = None,
        search_query_native: Annotated[Optional[StrictStr], Field(description="Specify a URL-encoded search query. Connected providers use their provider-specific syntax, while Nylas Agent Accounts use Nylas full-text search syntax. The query parameters that you can use alongside `search_query_native` depend on the provider:  - **Google**: `in`, `limit`, and `page_token` - **Microsoft**: `in`, `limit`, and `page_token` - **IMAP/Yahoo/iCloud**: Any parameter - **EWS**: Any parameter _except_ `thread_id` - **Nylas Agent Accounts**: Any other parameter supported for Agent Accounts by this endpoint  For an overview of searching messages and threads with `search_query_native` across providers, see [Searching with Nylas](/docs/dev-guide/best-practices/search/#search-messages-and-threads-using-search_query_native). If you're using a Nylas Agent Account, see [Email search for Agent Accounts](/docs/v3/agent-accounts/email-search/) for the complete Nylas search syntax, examples, and limits.")] = None,
        select: Annotated[Optional[StrictStr], Field(description="Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.")] = None,
        shared_from: Annotated[Optional[StrictStr], Field(description="(Microsoft only) When provided, Nylas returns items that were shared from the specified email address. It also accepts grant ID. This parameter only accepts single email address or grant ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information.")] = None,
        starred: Annotated[Optional[StrictBool], Field(description="When `true`, Nylas returns starred messages.  EWS only supports starred messages on Microsoft Exchange 2010 or later.")] = None,
        subject: Annotated[Optional[StrictStr], Field(description="Return messages with a matching subject. This filter is case-sensitive and returns partial matches.")] = None,
        thread_id: Annotated[Optional[StrictStr], Field(description="Return messages in the specified thread.")] = None,
        to: Annotated[Optional[StrictStr], Field(description="Return messages sent to the specified email address.  For Microsoft grants, Nylas sometimes doesn't return messages that satisfy the conditions of this query parameter. This is because of a limitation on the provider. Instead, you can use the `thread_id` to retrieve a specific conversation.")] = None,
        unread: Annotated[Optional[StrictBool], Field(description="When `true`, Nylas returns unread messages.")] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> RESTResponseType:
        """Return all Messages

        Returns all messages using [standard pagination](/docs/reference/api/#pagination).  <div id=\"admonition-warning\"> ⚠️ <b>Your users receive a large number of messages</b>. If you encounter <a href=\"/docs/api/errors/400-response/\"><code>429</code> errors</a> or provider <a href=\"/docs/dev-guide/platform/rate-limits/\">rate limits</a> when listing messages, Nylas recommends you set the <code>limit</code> parameter to 20 and add <a href=\"#query-parameters\">query parameters</a> to your request to limit the results.</div>

        :param grant_id: ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token. (required)
        :type grant_id: str
        :param any_email: Return messages that were sent to or received from this comma-separated list of email addresses (for example, `leyah@example.com,nyla@example.com`). Nylas returns messages that contain one of the specified email addresses in the To, From, CC, or BCC fields. You can specify up to 25 email addresses per request.
        :type any_email: str
        :param bcc: Return messages that include the specified email address in the BCC list. Because most SMTP gateways remove BCC information, Nylas usually returns messages sent from the current grant.  For Microsoft grants, Nylas sometimes doesn't return messages that satisfy the conditions of this query parameter. This is because of a limitation on the provider. Instead, you can use the `thread_id` to retrieve a specific conversation.
        :type bcc: str
        :param cc: Return messages that include the specified email address in the CC list.  For Microsoft grants, Nylas sometimes doesn't return messages that satisfy the conditions of this query parameter. This is because of a limitation on the provider. Instead, you can use the `thread_id` to retrieve a specific conversation.
        :type cc: str
        :param fields: Return the specified data for each message.  - `standard`: Returns the standard message payload. - `include_headers`: Returns messages and their full set of headers. - `include_basic_headers`: Returns messages with only the three RFC threading headers   (`Message-ID`, `In-Reply-To`, `References`) in the `headers` array. Use this option when you   only need to track message identity and thread relationships — payload size is significantly   smaller than `include_headers`. - `include_tracking_options`: Returns messages and their [tracking settings](/docs/v3/email/message-tracking/). - `include_junk_reason`: (Agent Accounts only) Returns messages with the `junk_reason` object on   messages in the Junk folder. - `raw_mime`: Returns the `grant_id`, `object`, `id`, and `raw_mime` fields for each message.
        :type fields: str
        :param var_from: Return messages sent from the specified email address. If you want to filter for messages sent from the current grant, use the `in` query parameter and specify the Sent folder instead.  For Microsoft grants, Nylas sometimes doesn't return messages that satisfy the conditions of this query parameter. This is because of a limitation on the provider. Instead, you can use the `thread_id` to retrieve a specific conversation.
        :type var_from: str
        :param has_attachment: When `true`, Nylas returns messages that include attachments.
        :type has_attachment: bool
        :param var_in: Return messages in the specified folder or label, by folder ID. Required when using `shared_from` or `query_imap`.
        :type var_in: str
        :param limit: The maximum number of objects to return. See [Pagination](/docs/reference/api/#pagination) for more information.
        :type limit: int
        :param metadata_pair: Pass one indexed metadata key/value pair (for example, `?metadata_pair=key1:value`) to search for objects. The key must be `key1`, `key2`, `key3`, `key4`, or `key5`. See [Metadata](/docs/reference/api/#metadata) for more information.
        :type metadata_pair: str
        :param modified_after: (EWS only) Return messages modified after the specified time, in seconds using the Unix timestamp format.
        :type modified_after: int
        :param modified_before: (EWS only) Return messages modified before the specified time, in seconds using the Unix timestamp format.
        :type modified_before: int
        :param order_direction: Use with `metadata_pair` only. Orders the results by when metadata was first set on each message. `asc` returns the oldest first and `desc` returns the newest first. Pass the same value with `page_token` on every page.
        :type order_direction: str
        :param page_token: An identifier that specifies which page of data to return. You can get this value from the `next_cursor` response field. See [Pagination](/docs/reference/api/#pagination) for more information.
        :type page_token: str
        :param query_imap: (IMAP, Yahoo, and iCloud only) When `true`, Nylas queries the IMAP server directly instead of the Nylas database. You also need to set the `in` query parameter in your request so Nylas knows which folder to query.
        :type query_imap: bool
        :param received_after: Return messages received after the specified time, in seconds using the Unix timestamp format.
        :type received_after: int
        :param received_before: Return messages received before the specified time, in seconds using the Unix timestamp format.
        :type received_before: int
        :param search_query_native: Specify a URL-encoded search query. Connected providers use their provider-specific syntax, while Nylas Agent Accounts use Nylas full-text search syntax. The query parameters that you can use alongside `search_query_native` depend on the provider:  - **Google**: `in`, `limit`, and `page_token` - **Microsoft**: `in`, `limit`, and `page_token` - **IMAP/Yahoo/iCloud**: Any parameter - **EWS**: Any parameter _except_ `thread_id` - **Nylas Agent Accounts**: Any other parameter supported for Agent Accounts by this endpoint  For an overview of searching messages and threads with `search_query_native` across providers, see [Searching with Nylas](/docs/dev-guide/best-practices/search/#search-messages-and-threads-using-search_query_native). If you're using a Nylas Agent Account, see [Email search for Agent Accounts](/docs/v3/agent-accounts/email-search/) for the complete Nylas search syntax, examples, and limits.
        :type search_query_native: str
        :param select: Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.
        :type select: str
        :param shared_from: (Microsoft only) When provided, Nylas returns items that were shared from the specified email address. It also accepts grant ID. This parameter only accepts single email address or grant ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information.
        :type shared_from: str
        :param starred: When `true`, Nylas returns starred messages.  EWS only supports starred messages on Microsoft Exchange 2010 or later.
        :type starred: bool
        :param subject: Return messages with a matching subject. This filter is case-sensitive and returns partial matches.
        :type subject: str
        :param thread_id: Return messages in the specified thread.
        :type thread_id: str
        :param to: Return messages sent to the specified email address.  For Microsoft grants, Nylas sometimes doesn't return messages that satisfy the conditions of this query parameter. This is because of a limitation on the provider. Instead, you can use the `thread_id` to retrieve a specific conversation.
        :type to: str
        :param unread: When `true`, Nylas returns unread messages.
        :type unread: bool
        :param _request_timeout: timeout setting for this request. If one
                                 number provided, it will be total request
                                 timeout. It can also be a pair (tuple) of
                                 (connection, read) timeouts.
        :type _request_timeout: int, tuple(int, int), optional
        :param _request_auth: set to override the auth_settings for an a single
                              request; this effectively ignores the
                              authentication in the spec for a single request.
        :type _request_auth: dict, optional
        :param _content_type: force content-type for the request.
        :type _content_type: str, Optional
        :param _headers: set to override the headers for a single
                         request; this effectively ignores the headers
                         in the spec for a single request.
        :type _headers: dict, optional
        :param _host_index: set to override the host_index for a single
                            request; this effectively ignores the host_index
                            in the spec for a single request.
        :type _host_index: int, optional
        :return: Returns the result object.
        """ # noqa: E501

        _param = self._get_messages_serialize(
            grant_id=grant_id,
            any_email=any_email,
            bcc=bcc,
            cc=cc,
            fields=fields,
            var_from=var_from,
            has_attachment=has_attachment,
            var_in=var_in,
            limit=limit,
            metadata_pair=metadata_pair,
            modified_after=modified_after,
            modified_before=modified_before,
            order_direction=order_direction,
            page_token=page_token,
            query_imap=query_imap,
            received_after=received_after,
            received_before=received_before,
            search_query_native=search_query_native,
            select=select,
            shared_from=shared_from,
            starred=starred,
            subject=subject,
            thread_id=thread_id,
            to=to,
            unread=unread,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "InlineObject31",
            '400': "Error2",
            '401': "Error9",
            '403': "Error11",
            '404': "Error10",
            '429': "Error6",
            '504': "Error1",
        }
        response_data = await self.api_client.call_api(
            *_param,
            _request_timeout=_request_timeout
        )
        return response_data.response


    @validate_call
    def get_messages_sync(
        self,
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.")],
        any_email: Annotated[Optional[StrictStr], Field(description="Return messages that were sent to or received from this comma-separated list of email addresses (for example, `leyah@example.com,nyla@example.com`). Nylas returns messages that contain one of the specified email addresses in the To, From, CC, or BCC fields. You can specify up to 25 email addresses per request.")] = None,
        bcc: Annotated[Optional[StrictStr], Field(description="Return messages that include the specified email address in the BCC list. Because most SMTP gateways remove BCC information, Nylas usually returns messages sent from the current grant.  For Microsoft grants, Nylas sometimes doesn't return messages that satisfy the conditions of this query parameter. This is because of a limitation on the provider. Instead, you can use the `thread_id` to retrieve a specific conversation.")] = None,
        cc: Annotated[Optional[StrictStr], Field(description="Return messages that include the specified email address in the CC list.  For Microsoft grants, Nylas sometimes doesn't return messages that satisfy the conditions of this query parameter. This is because of a limitation on the provider. Instead, you can use the `thread_id` to retrieve a specific conversation.")] = None,
        fields: Annotated[Optional[StrictStr], Field(description="Return the specified data for each message.  - `standard`: Returns the standard message payload. - `include_headers`: Returns messages and their full set of headers. - `include_basic_headers`: Returns messages with only the three RFC threading headers   (`Message-ID`, `In-Reply-To`, `References`) in the `headers` array. Use this option when you   only need to track message identity and thread relationships — payload size is significantly   smaller than `include_headers`. - `include_tracking_options`: Returns messages and their [tracking settings](/docs/v3/email/message-tracking/). - `include_junk_reason`: (Agent Accounts only) Returns messages with the `junk_reason` object on   messages in the Junk folder. - `raw_mime`: Returns the `grant_id`, `object`, `id`, and `raw_mime` fields for each message.")] = None,
        var_from: Annotated[Optional[StrictStr], Field(description="Return messages sent from the specified email address. If you want to filter for messages sent from the current grant, use the `in` query parameter and specify the Sent folder instead.  For Microsoft grants, Nylas sometimes doesn't return messages that satisfy the conditions of this query parameter. This is because of a limitation on the provider. Instead, you can use the `thread_id` to retrieve a specific conversation.")] = None,
        has_attachment: Annotated[Optional[StrictBool], Field(description="When `true`, Nylas returns messages that include attachments.")] = None,
        var_in: Annotated[Optional[StrictStr], Field(description="Return messages in the specified folder or label, by folder ID. Required when using `shared_from` or `query_imap`.")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=200, strict=True)]], Field(description="The maximum number of objects to return. See [Pagination](/docs/reference/api/#pagination) for more information.")] = None,
        metadata_pair: Annotated[Optional[StrictStr], Field(description="Pass one indexed metadata key/value pair (for example, `?metadata_pair=key1:value`) to search for objects. The key must be `key1`, `key2`, `key3`, `key4`, or `key5`. See [Metadata](/docs/reference/api/#metadata) for more information.")] = None,
        modified_after: Annotated[Optional[StrictInt], Field(description="(EWS only) Return messages modified after the specified time, in seconds using the Unix timestamp format.")] = None,
        modified_before: Annotated[Optional[StrictInt], Field(description="(EWS only) Return messages modified before the specified time, in seconds using the Unix timestamp format.")] = None,
        order_direction: Annotated[Optional[StrictStr], Field(description="Use with `metadata_pair` only. Orders the results by when metadata was first set on each message. `asc` returns the oldest first and `desc` returns the newest first. Pass the same value with `page_token` on every page.")] = None,
        page_token: Annotated[Optional[StrictStr], Field(description="An identifier that specifies which page of data to return. You can get this value from the `next_cursor` response field. See [Pagination](/docs/reference/api/#pagination) for more information.")] = None,
        query_imap: Annotated[Optional[StrictBool], Field(description="(IMAP, Yahoo, and iCloud only) When `true`, Nylas queries the IMAP server directly instead of the Nylas database. You also need to set the `in` query parameter in your request so Nylas knows which folder to query.")] = None,
        received_after: Annotated[Optional[StrictInt], Field(description="Return messages received after the specified time, in seconds using the Unix timestamp format.")] = None,
        received_before: Annotated[Optional[StrictInt], Field(description="Return messages received before the specified time, in seconds using the Unix timestamp format.")] = None,
        search_query_native: Annotated[Optional[StrictStr], Field(description="Specify a URL-encoded search query. Connected providers use their provider-specific syntax, while Nylas Agent Accounts use Nylas full-text search syntax. The query parameters that you can use alongside `search_query_native` depend on the provider:  - **Google**: `in`, `limit`, and `page_token` - **Microsoft**: `in`, `limit`, and `page_token` - **IMAP/Yahoo/iCloud**: Any parameter - **EWS**: Any parameter _except_ `thread_id` - **Nylas Agent Accounts**: Any other parameter supported for Agent Accounts by this endpoint  For an overview of searching messages and threads with `search_query_native` across providers, see [Searching with Nylas](/docs/dev-guide/best-practices/search/#search-messages-and-threads-using-search_query_native). If you're using a Nylas Agent Account, see [Email search for Agent Accounts](/docs/v3/agent-accounts/email-search/) for the complete Nylas search syntax, examples, and limits.")] = None,
        select: Annotated[Optional[StrictStr], Field(description="Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.")] = None,
        shared_from: Annotated[Optional[StrictStr], Field(description="(Microsoft only) When provided, Nylas returns items that were shared from the specified email address. It also accepts grant ID. This parameter only accepts single email address or grant ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information.")] = None,
        starred: Annotated[Optional[StrictBool], Field(description="When `true`, Nylas returns starred messages.  EWS only supports starred messages on Microsoft Exchange 2010 or later.")] = None,
        subject: Annotated[Optional[StrictStr], Field(description="Return messages with a matching subject. This filter is case-sensitive and returns partial matches.")] = None,
        thread_id: Annotated[Optional[StrictStr], Field(description="Return messages in the specified thread.")] = None,
        to: Annotated[Optional[StrictStr], Field(description="Return messages sent to the specified email address.  For Microsoft grants, Nylas sometimes doesn't return messages that satisfy the conditions of this query parameter. This is because of a limitation on the provider. Instead, you can use the `thread_id` to retrieve a specific conversation.")] = None,
        unread: Annotated[Optional[StrictBool], Field(description="When `true`, Nylas returns unread messages.")] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> InlineObject31:
        """Return all Messages (synchronous)

        Synchronous variant of :meth:`get_messages`. It calls the asynchronous
        method and blocks until it completes.
        """ # noqa: E501
        return run_sync(
            self.get_messages(
                grant_id=grant_id,
                any_email=any_email,
                bcc=bcc,
                cc=cc,
                fields=fields,
                var_from=var_from,
                has_attachment=has_attachment,
                var_in=var_in,
                limit=limit,
                metadata_pair=metadata_pair,
                modified_after=modified_after,
                modified_before=modified_before,
                order_direction=order_direction,
                page_token=page_token,
                query_imap=query_imap,
                received_after=received_after,
                received_before=received_before,
                search_query_native=search_query_native,
                select=select,
                shared_from=shared_from,
                starred=starred,
                subject=subject,
                thread_id=thread_id,
                to=to,
                unread=unread,
                _request_timeout=_request_timeout,
                _request_auth=_request_auth,
                _content_type=_content_type,
                _headers=_headers,
                _host_index=_host_index,
            )
        )


    @validate_call
    def get_messages_sync_with_http_info(
        self,
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.")],
        any_email: Annotated[Optional[StrictStr], Field(description="Return messages that were sent to or received from this comma-separated list of email addresses (for example, `leyah@example.com,nyla@example.com`). Nylas returns messages that contain one of the specified email addresses in the To, From, CC, or BCC fields. You can specify up to 25 email addresses per request.")] = None,
        bcc: Annotated[Optional[StrictStr], Field(description="Return messages that include the specified email address in the BCC list. Because most SMTP gateways remove BCC information, Nylas usually returns messages sent from the current grant.  For Microsoft grants, Nylas sometimes doesn't return messages that satisfy the conditions of this query parameter. This is because of a limitation on the provider. Instead, you can use the `thread_id` to retrieve a specific conversation.")] = None,
        cc: Annotated[Optional[StrictStr], Field(description="Return messages that include the specified email address in the CC list.  For Microsoft grants, Nylas sometimes doesn't return messages that satisfy the conditions of this query parameter. This is because of a limitation on the provider. Instead, you can use the `thread_id` to retrieve a specific conversation.")] = None,
        fields: Annotated[Optional[StrictStr], Field(description="Return the specified data for each message.  - `standard`: Returns the standard message payload. - `include_headers`: Returns messages and their full set of headers. - `include_basic_headers`: Returns messages with only the three RFC threading headers   (`Message-ID`, `In-Reply-To`, `References`) in the `headers` array. Use this option when you   only need to track message identity and thread relationships — payload size is significantly   smaller than `include_headers`. - `include_tracking_options`: Returns messages and their [tracking settings](/docs/v3/email/message-tracking/). - `include_junk_reason`: (Agent Accounts only) Returns messages with the `junk_reason` object on   messages in the Junk folder. - `raw_mime`: Returns the `grant_id`, `object`, `id`, and `raw_mime` fields for each message.")] = None,
        var_from: Annotated[Optional[StrictStr], Field(description="Return messages sent from the specified email address. If you want to filter for messages sent from the current grant, use the `in` query parameter and specify the Sent folder instead.  For Microsoft grants, Nylas sometimes doesn't return messages that satisfy the conditions of this query parameter. This is because of a limitation on the provider. Instead, you can use the `thread_id` to retrieve a specific conversation.")] = None,
        has_attachment: Annotated[Optional[StrictBool], Field(description="When `true`, Nylas returns messages that include attachments.")] = None,
        var_in: Annotated[Optional[StrictStr], Field(description="Return messages in the specified folder or label, by folder ID. Required when using `shared_from` or `query_imap`.")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=200, strict=True)]], Field(description="The maximum number of objects to return. See [Pagination](/docs/reference/api/#pagination) for more information.")] = None,
        metadata_pair: Annotated[Optional[StrictStr], Field(description="Pass one indexed metadata key/value pair (for example, `?metadata_pair=key1:value`) to search for objects. The key must be `key1`, `key2`, `key3`, `key4`, or `key5`. See [Metadata](/docs/reference/api/#metadata) for more information.")] = None,
        modified_after: Annotated[Optional[StrictInt], Field(description="(EWS only) Return messages modified after the specified time, in seconds using the Unix timestamp format.")] = None,
        modified_before: Annotated[Optional[StrictInt], Field(description="(EWS only) Return messages modified before the specified time, in seconds using the Unix timestamp format.")] = None,
        order_direction: Annotated[Optional[StrictStr], Field(description="Use with `metadata_pair` only. Orders the results by when metadata was first set on each message. `asc` returns the oldest first and `desc` returns the newest first. Pass the same value with `page_token` on every page.")] = None,
        page_token: Annotated[Optional[StrictStr], Field(description="An identifier that specifies which page of data to return. You can get this value from the `next_cursor` response field. See [Pagination](/docs/reference/api/#pagination) for more information.")] = None,
        query_imap: Annotated[Optional[StrictBool], Field(description="(IMAP, Yahoo, and iCloud only) When `true`, Nylas queries the IMAP server directly instead of the Nylas database. You also need to set the `in` query parameter in your request so Nylas knows which folder to query.")] = None,
        received_after: Annotated[Optional[StrictInt], Field(description="Return messages received after the specified time, in seconds using the Unix timestamp format.")] = None,
        received_before: Annotated[Optional[StrictInt], Field(description="Return messages received before the specified time, in seconds using the Unix timestamp format.")] = None,
        search_query_native: Annotated[Optional[StrictStr], Field(description="Specify a URL-encoded search query. Connected providers use their provider-specific syntax, while Nylas Agent Accounts use Nylas full-text search syntax. The query parameters that you can use alongside `search_query_native` depend on the provider:  - **Google**: `in`, `limit`, and `page_token` - **Microsoft**: `in`, `limit`, and `page_token` - **IMAP/Yahoo/iCloud**: Any parameter - **EWS**: Any parameter _except_ `thread_id` - **Nylas Agent Accounts**: Any other parameter supported for Agent Accounts by this endpoint  For an overview of searching messages and threads with `search_query_native` across providers, see [Searching with Nylas](/docs/dev-guide/best-practices/search/#search-messages-and-threads-using-search_query_native). If you're using a Nylas Agent Account, see [Email search for Agent Accounts](/docs/v3/agent-accounts/email-search/) for the complete Nylas search syntax, examples, and limits.")] = None,
        select: Annotated[Optional[StrictStr], Field(description="Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.")] = None,
        shared_from: Annotated[Optional[StrictStr], Field(description="(Microsoft only) When provided, Nylas returns items that were shared from the specified email address. It also accepts grant ID. This parameter only accepts single email address or grant ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information.")] = None,
        starred: Annotated[Optional[StrictBool], Field(description="When `true`, Nylas returns starred messages.  EWS only supports starred messages on Microsoft Exchange 2010 or later.")] = None,
        subject: Annotated[Optional[StrictStr], Field(description="Return messages with a matching subject. This filter is case-sensitive and returns partial matches.")] = None,
        thread_id: Annotated[Optional[StrictStr], Field(description="Return messages in the specified thread.")] = None,
        to: Annotated[Optional[StrictStr], Field(description="Return messages sent to the specified email address.  For Microsoft grants, Nylas sometimes doesn't return messages that satisfy the conditions of this query parameter. This is because of a limitation on the provider. Instead, you can use the `thread_id` to retrieve a specific conversation.")] = None,
        unread: Annotated[Optional[StrictBool], Field(description="When `true`, Nylas returns unread messages.")] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> ApiResponse[InlineObject31]:
        """Return all Messages (synchronous)

        Synchronous variant of :meth:`get_messages_with_http_info`. It calls the
        asynchronous method and blocks until it completes.
        """ # noqa: E501
        return run_sync(
            self.get_messages_with_http_info(
                grant_id=grant_id,
                any_email=any_email,
                bcc=bcc,
                cc=cc,
                fields=fields,
                var_from=var_from,
                has_attachment=has_attachment,
                var_in=var_in,
                limit=limit,
                metadata_pair=metadata_pair,
                modified_after=modified_after,
                modified_before=modified_before,
                order_direction=order_direction,
                page_token=page_token,
                query_imap=query_imap,
                received_after=received_after,
                received_before=received_before,
                search_query_native=search_query_native,
                select=select,
                shared_from=shared_from,
                starred=starred,
                subject=subject,
                thread_id=thread_id,
                to=to,
                unread=unread,
                _request_timeout=_request_timeout,
                _request_auth=_request_auth,
                _content_type=_content_type,
                _headers=_headers,
                _host_index=_host_index,
            )
        )


    @validate_call
    def get_messages_sync_without_preload_content(
        self,
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.")],
        any_email: Annotated[Optional[StrictStr], Field(description="Return messages that were sent to or received from this comma-separated list of email addresses (for example, `leyah@example.com,nyla@example.com`). Nylas returns messages that contain one of the specified email addresses in the To, From, CC, or BCC fields. You can specify up to 25 email addresses per request.")] = None,
        bcc: Annotated[Optional[StrictStr], Field(description="Return messages that include the specified email address in the BCC list. Because most SMTP gateways remove BCC information, Nylas usually returns messages sent from the current grant.  For Microsoft grants, Nylas sometimes doesn't return messages that satisfy the conditions of this query parameter. This is because of a limitation on the provider. Instead, you can use the `thread_id` to retrieve a specific conversation.")] = None,
        cc: Annotated[Optional[StrictStr], Field(description="Return messages that include the specified email address in the CC list.  For Microsoft grants, Nylas sometimes doesn't return messages that satisfy the conditions of this query parameter. This is because of a limitation on the provider. Instead, you can use the `thread_id` to retrieve a specific conversation.")] = None,
        fields: Annotated[Optional[StrictStr], Field(description="Return the specified data for each message.  - `standard`: Returns the standard message payload. - `include_headers`: Returns messages and their full set of headers. - `include_basic_headers`: Returns messages with only the three RFC threading headers   (`Message-ID`, `In-Reply-To`, `References`) in the `headers` array. Use this option when you   only need to track message identity and thread relationships — payload size is significantly   smaller than `include_headers`. - `include_tracking_options`: Returns messages and their [tracking settings](/docs/v3/email/message-tracking/). - `include_junk_reason`: (Agent Accounts only) Returns messages with the `junk_reason` object on   messages in the Junk folder. - `raw_mime`: Returns the `grant_id`, `object`, `id`, and `raw_mime` fields for each message.")] = None,
        var_from: Annotated[Optional[StrictStr], Field(description="Return messages sent from the specified email address. If you want to filter for messages sent from the current grant, use the `in` query parameter and specify the Sent folder instead.  For Microsoft grants, Nylas sometimes doesn't return messages that satisfy the conditions of this query parameter. This is because of a limitation on the provider. Instead, you can use the `thread_id` to retrieve a specific conversation.")] = None,
        has_attachment: Annotated[Optional[StrictBool], Field(description="When `true`, Nylas returns messages that include attachments.")] = None,
        var_in: Annotated[Optional[StrictStr], Field(description="Return messages in the specified folder or label, by folder ID. Required when using `shared_from` or `query_imap`.")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=200, strict=True)]], Field(description="The maximum number of objects to return. See [Pagination](/docs/reference/api/#pagination) for more information.")] = None,
        metadata_pair: Annotated[Optional[StrictStr], Field(description="Pass one indexed metadata key/value pair (for example, `?metadata_pair=key1:value`) to search for objects. The key must be `key1`, `key2`, `key3`, `key4`, or `key5`. See [Metadata](/docs/reference/api/#metadata) for more information.")] = None,
        modified_after: Annotated[Optional[StrictInt], Field(description="(EWS only) Return messages modified after the specified time, in seconds using the Unix timestamp format.")] = None,
        modified_before: Annotated[Optional[StrictInt], Field(description="(EWS only) Return messages modified before the specified time, in seconds using the Unix timestamp format.")] = None,
        order_direction: Annotated[Optional[StrictStr], Field(description="Use with `metadata_pair` only. Orders the results by when metadata was first set on each message. `asc` returns the oldest first and `desc` returns the newest first. Pass the same value with `page_token` on every page.")] = None,
        page_token: Annotated[Optional[StrictStr], Field(description="An identifier that specifies which page of data to return. You can get this value from the `next_cursor` response field. See [Pagination](/docs/reference/api/#pagination) for more information.")] = None,
        query_imap: Annotated[Optional[StrictBool], Field(description="(IMAP, Yahoo, and iCloud only) When `true`, Nylas queries the IMAP server directly instead of the Nylas database. You also need to set the `in` query parameter in your request so Nylas knows which folder to query.")] = None,
        received_after: Annotated[Optional[StrictInt], Field(description="Return messages received after the specified time, in seconds using the Unix timestamp format.")] = None,
        received_before: Annotated[Optional[StrictInt], Field(description="Return messages received before the specified time, in seconds using the Unix timestamp format.")] = None,
        search_query_native: Annotated[Optional[StrictStr], Field(description="Specify a URL-encoded search query. Connected providers use their provider-specific syntax, while Nylas Agent Accounts use Nylas full-text search syntax. The query parameters that you can use alongside `search_query_native` depend on the provider:  - **Google**: `in`, `limit`, and `page_token` - **Microsoft**: `in`, `limit`, and `page_token` - **IMAP/Yahoo/iCloud**: Any parameter - **EWS**: Any parameter _except_ `thread_id` - **Nylas Agent Accounts**: Any other parameter supported for Agent Accounts by this endpoint  For an overview of searching messages and threads with `search_query_native` across providers, see [Searching with Nylas](/docs/dev-guide/best-practices/search/#search-messages-and-threads-using-search_query_native). If you're using a Nylas Agent Account, see [Email search for Agent Accounts](/docs/v3/agent-accounts/email-search/) for the complete Nylas search syntax, examples, and limits.")] = None,
        select: Annotated[Optional[StrictStr], Field(description="Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.")] = None,
        shared_from: Annotated[Optional[StrictStr], Field(description="(Microsoft only) When provided, Nylas returns items that were shared from the specified email address. It also accepts grant ID. This parameter only accepts single email address or grant ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information.")] = None,
        starred: Annotated[Optional[StrictBool], Field(description="When `true`, Nylas returns starred messages.  EWS only supports starred messages on Microsoft Exchange 2010 or later.")] = None,
        subject: Annotated[Optional[StrictStr], Field(description="Return messages with a matching subject. This filter is case-sensitive and returns partial matches.")] = None,
        thread_id: Annotated[Optional[StrictStr], Field(description="Return messages in the specified thread.")] = None,
        to: Annotated[Optional[StrictStr], Field(description="Return messages sent to the specified email address.  For Microsoft grants, Nylas sometimes doesn't return messages that satisfy the conditions of this query parameter. This is because of a limitation on the provider. Instead, you can use the `thread_id` to retrieve a specific conversation.")] = None,
        unread: Annotated[Optional[StrictBool], Field(description="When `true`, Nylas returns unread messages.")] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> RESTResponseType:
        """Return all Messages (synchronous)

        Synchronous variant of :meth:`get_messages_without_preload_content`. It calls
        the asynchronous method and blocks until it completes.
        """ # noqa: E501
        return run_sync(
            self.get_messages_without_preload_content(
                grant_id=grant_id,
                any_email=any_email,
                bcc=bcc,
                cc=cc,
                fields=fields,
                var_from=var_from,
                has_attachment=has_attachment,
                var_in=var_in,
                limit=limit,
                metadata_pair=metadata_pair,
                modified_after=modified_after,
                modified_before=modified_before,
                order_direction=order_direction,
                page_token=page_token,
                query_imap=query_imap,
                received_after=received_after,
                received_before=received_before,
                search_query_native=search_query_native,
                select=select,
                shared_from=shared_from,
                starred=starred,
                subject=subject,
                thread_id=thread_id,
                to=to,
                unread=unread,
                _request_timeout=_request_timeout,
                _request_auth=_request_auth,
                _content_type=_content_type,
                _headers=_headers,
                _host_index=_host_index,
            )
        )


    def _get_messages_serialize(
        self,
        grant_id,
        any_email,
        bcc,
        cc,
        fields,
        var_from,
        has_attachment,
        var_in,
        limit,
        metadata_pair,
        modified_after,
        modified_before,
        order_direction,
        page_token,
        query_imap,
        received_after,
        received_before,
        search_query_native,
        select,
        shared_from,
        starred,
        subject,
        thread_id,
        to,
        unread,
        _request_auth,
        _content_type,
        _headers,
        _host_index,
    ) -> RequestSerialized:

        _host = None

        _collection_formats: Dict[str, str] = {
        }

        _path_params: Dict[str, str] = {}
        _query_params: List[Tuple[str, str]] = []
        _header_params: Dict[str, Any] = self.api_client._merge_headers(_headers)
        _form_params: List[Tuple[str, str]] = []
        _files: Dict[
            str, Union[str, bytes, List[str], List[bytes], List[Tuple[str, bytes]]]
        ] = {}
        _body_params: Optional[bytes] = None

        # process the path parameters
        if grant_id is not None:
            _path_params['grant_id'] = grant_id
        # process the query parameters
        if any_email is not None:
            
            _query_params.append(('any_email', any_email))
            
        if bcc is not None:
            
            _query_params.append(('bcc', bcc))
            
        if cc is not None:
            
            _query_params.append(('cc', cc))
            
        if fields is not None:
            
            _query_params.append(('fields', fields))
            
        if var_from is not None:
            
            _query_params.append(('from', var_from))
            
        if has_attachment is not None:
            
            _query_params.append(('has_attachment', has_attachment))
            
        if var_in is not None:
            
            _query_params.append(('in', var_in))
            
        if limit is not None:
            
            _query_params.append(('limit', limit))
            
        if metadata_pair is not None:
            
            _query_params.append(('metadata_pair', metadata_pair))
            
        if modified_after is not None:
            
            _query_params.append(('modified_after', modified_after))
            
        if modified_before is not None:
            
            _query_params.append(('modified_before', modified_before))
            
        if order_direction is not None:
            
            _query_params.append(('order_direction', order_direction))
            
        if page_token is not None:
            
            _query_params.append(('page_token', page_token))
            
        if query_imap is not None:
            
            _query_params.append(('query_imap', query_imap))
            
        if received_after is not None:
            
            _query_params.append(('received_after', received_after))
            
        if received_before is not None:
            
            _query_params.append(('received_before', received_before))
            
        if search_query_native is not None:
            
            _query_params.append(('search_query_native', search_query_native))
            
        if select is not None:
            
            _query_params.append(('select', select))
            
        if shared_from is not None:
            
            _query_params.append(('shared_from', shared_from))
            
        if starred is not None:
            
            _query_params.append(('starred', starred))
            
        if subject is not None:
            
            _query_params.append(('subject', subject))
            
        if thread_id is not None:
            
            _query_params.append(('thread_id', thread_id))
            
        if to is not None:
            
            _query_params.append(('to', to))
            
        if unread is not None:
            
            _query_params.append(('unread', unread))
            
        # process the header parameters
        # process the form parameters
        # process the body parameter


        # set the HTTP header `Accept`
        if not any(key.lower() == 'accept' for key in _header_params):
            _header_params['Accept'] = self.api_client.select_header_accept(
                [
                    'application/json'
                ]
            )


        # authentication setting
        _auth_settings: List[str] = [
            'ACCESS_TOKEN', 
            'NYLAS_API_KEY'
        ]

        return self.api_client.param_serialize(
            method='GET',
            resource_path='/v3/grants/{grant_id}/messages',
            path_params=_path_params,
            query_params=_query_params,
            header_params=_header_params,
            body=_body_params,
            post_params=_form_params,
            files=_files,
            auth_settings=_auth_settings,
            collection_formats=_collection_formats,
            _host=_host,
            _request_auth=_request_auth
        )




    @validate_call
    async def get_messages_id(
        self,
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.")],
        message_id: Annotated[StrictStr, Field(description="ID of the message to access. We recommend you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`).")],
        fields: Annotated[Optional[StrictStr], Field(description="Return the specified data for each message.   - `standard`: Returns the standard message payload.  - `include_headers`: Returns the message and its full set of headers.  - `include_basic_headers`: Returns the message with only the three RFC threading headers    (`Message-ID`, `In-Reply-To`, `References`) in the `headers` array. Use this option when you    only need to track message identity and thread relationships — payload size is significantly    smaller than `include_headers`.  - `include_tracking_options`: Returns the message and its [tracking settings](/docs/v3/email/message-tracking/).  - `include_junk_reason`: (Agent Accounts only) Returns the message with the `junk_reason` object    if the message is in the Junk folder.  - `raw_mime`: Returns the `grant_id`, `object`, `id`, and `raw_mime` fields for the message.")] = None,
        select: Annotated[Optional[StrictStr], Field(description="Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.")] = None,
        query_imap: Annotated[Optional[StrictBool], Field(description="(IMAP, iCloud, and Yahoo only) When `true`, Nylas queries from the IMAP server directly instead of the Nylas database.")] = None,
        shared_from: Annotated[Optional[StrictStr], Field(description="(Microsoft only) When provided, Nylas returns items that were shared from the specified email address. It also accepts grant ID. This parameter only accepts single email address or grant ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information.")] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> InlineObject32:
        """Return a Message

        Returns the specified message.

        :param grant_id: ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token. (required)
        :type grant_id: str
        :param message_id: ID of the message to access. We recommend you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`). (required)
        :type message_id: str
        :param fields: Return the specified data for each message.   - `standard`: Returns the standard message payload.  - `include_headers`: Returns the message and its full set of headers.  - `include_basic_headers`: Returns the message with only the three RFC threading headers    (`Message-ID`, `In-Reply-To`, `References`) in the `headers` array. Use this option when you    only need to track message identity and thread relationships — payload size is significantly    smaller than `include_headers`.  - `include_tracking_options`: Returns the message and its [tracking settings](/docs/v3/email/message-tracking/).  - `include_junk_reason`: (Agent Accounts only) Returns the message with the `junk_reason` object    if the message is in the Junk folder.  - `raw_mime`: Returns the `grant_id`, `object`, `id`, and `raw_mime` fields for the message.
        :type fields: str
        :param select: Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.
        :type select: str
        :param query_imap: (IMAP, iCloud, and Yahoo only) When `true`, Nylas queries from the IMAP server directly instead of the Nylas database.
        :type query_imap: bool
        :param shared_from: (Microsoft only) When provided, Nylas returns items that were shared from the specified email address. It also accepts grant ID. This parameter only accepts single email address or grant ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information.
        :type shared_from: str
        :param _request_timeout: timeout setting for this request. If one
                                 number provided, it will be total request
                                 timeout. It can also be a pair (tuple) of
                                 (connection, read) timeouts.
        :type _request_timeout: int, tuple(int, int), optional
        :param _request_auth: set to override the auth_settings for an a single
                              request; this effectively ignores the
                              authentication in the spec for a single request.
        :type _request_auth: dict, optional
        :param _content_type: force content-type for the request.
        :type _content_type: str, Optional
        :param _headers: set to override the headers for a single
                         request; this effectively ignores the headers
                         in the spec for a single request.
        :type _headers: dict, optional
        :param _host_index: set to override the host_index for a single
                            request; this effectively ignores the host_index
                            in the spec for a single request.
        :type _host_index: int, optional
        :return: Returns the result object.
        """ # noqa: E501

        _param = self._get_messages_id_serialize(
            grant_id=grant_id,
            message_id=message_id,
            fields=fields,
            select=select,
            query_imap=query_imap,
            shared_from=shared_from,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "InlineObject32",
            '400': "Error2",
            '401': "Error9",
            '403': "Error11",
            '404': "Error10",
            '429': "Error6",
            '504': "Error1",
        }
        response_data = await self.api_client.call_api(
            *_param,
            _request_timeout=_request_timeout
        )
        await response_data.read()
        return self.api_client.response_deserialize(
            response_data=response_data,
            response_types_map=_response_types_map,
        ).data


    @validate_call
    async def get_messages_id_with_http_info(
        self,
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.")],
        message_id: Annotated[StrictStr, Field(description="ID of the message to access. We recommend you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`).")],
        fields: Annotated[Optional[StrictStr], Field(description="Return the specified data for each message.   - `standard`: Returns the standard message payload.  - `include_headers`: Returns the message and its full set of headers.  - `include_basic_headers`: Returns the message with only the three RFC threading headers    (`Message-ID`, `In-Reply-To`, `References`) in the `headers` array. Use this option when you    only need to track message identity and thread relationships — payload size is significantly    smaller than `include_headers`.  - `include_tracking_options`: Returns the message and its [tracking settings](/docs/v3/email/message-tracking/).  - `include_junk_reason`: (Agent Accounts only) Returns the message with the `junk_reason` object    if the message is in the Junk folder.  - `raw_mime`: Returns the `grant_id`, `object`, `id`, and `raw_mime` fields for the message.")] = None,
        select: Annotated[Optional[StrictStr], Field(description="Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.")] = None,
        query_imap: Annotated[Optional[StrictBool], Field(description="(IMAP, iCloud, and Yahoo only) When `true`, Nylas queries from the IMAP server directly instead of the Nylas database.")] = None,
        shared_from: Annotated[Optional[StrictStr], Field(description="(Microsoft only) When provided, Nylas returns items that were shared from the specified email address. It also accepts grant ID. This parameter only accepts single email address or grant ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information.")] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> ApiResponse[InlineObject32]:
        """Return a Message

        Returns the specified message.

        :param grant_id: ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token. (required)
        :type grant_id: str
        :param message_id: ID of the message to access. We recommend you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`). (required)
        :type message_id: str
        :param fields: Return the specified data for each message.   - `standard`: Returns the standard message payload.  - `include_headers`: Returns the message and its full set of headers.  - `include_basic_headers`: Returns the message with only the three RFC threading headers    (`Message-ID`, `In-Reply-To`, `References`) in the `headers` array. Use this option when you    only need to track message identity and thread relationships — payload size is significantly    smaller than `include_headers`.  - `include_tracking_options`: Returns the message and its [tracking settings](/docs/v3/email/message-tracking/).  - `include_junk_reason`: (Agent Accounts only) Returns the message with the `junk_reason` object    if the message is in the Junk folder.  - `raw_mime`: Returns the `grant_id`, `object`, `id`, and `raw_mime` fields for the message.
        :type fields: str
        :param select: Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.
        :type select: str
        :param query_imap: (IMAP, iCloud, and Yahoo only) When `true`, Nylas queries from the IMAP server directly instead of the Nylas database.
        :type query_imap: bool
        :param shared_from: (Microsoft only) When provided, Nylas returns items that were shared from the specified email address. It also accepts grant ID. This parameter only accepts single email address or grant ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information.
        :type shared_from: str
        :param _request_timeout: timeout setting for this request. If one
                                 number provided, it will be total request
                                 timeout. It can also be a pair (tuple) of
                                 (connection, read) timeouts.
        :type _request_timeout: int, tuple(int, int), optional
        :param _request_auth: set to override the auth_settings for an a single
                              request; this effectively ignores the
                              authentication in the spec for a single request.
        :type _request_auth: dict, optional
        :param _content_type: force content-type for the request.
        :type _content_type: str, Optional
        :param _headers: set to override the headers for a single
                         request; this effectively ignores the headers
                         in the spec for a single request.
        :type _headers: dict, optional
        :param _host_index: set to override the host_index for a single
                            request; this effectively ignores the host_index
                            in the spec for a single request.
        :type _host_index: int, optional
        :return: Returns the result object.
        """ # noqa: E501

        _param = self._get_messages_id_serialize(
            grant_id=grant_id,
            message_id=message_id,
            fields=fields,
            select=select,
            query_imap=query_imap,
            shared_from=shared_from,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "InlineObject32",
            '400': "Error2",
            '401': "Error9",
            '403': "Error11",
            '404': "Error10",
            '429': "Error6",
            '504': "Error1",
        }
        response_data = await self.api_client.call_api(
            *_param,
            _request_timeout=_request_timeout
        )
        await response_data.read()
        return self.api_client.response_deserialize(
            response_data=response_data,
            response_types_map=_response_types_map,
        )


    @validate_call
    async def get_messages_id_without_preload_content(
        self,
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.")],
        message_id: Annotated[StrictStr, Field(description="ID of the message to access. We recommend you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`).")],
        fields: Annotated[Optional[StrictStr], Field(description="Return the specified data for each message.   - `standard`: Returns the standard message payload.  - `include_headers`: Returns the message and its full set of headers.  - `include_basic_headers`: Returns the message with only the three RFC threading headers    (`Message-ID`, `In-Reply-To`, `References`) in the `headers` array. Use this option when you    only need to track message identity and thread relationships — payload size is significantly    smaller than `include_headers`.  - `include_tracking_options`: Returns the message and its [tracking settings](/docs/v3/email/message-tracking/).  - `include_junk_reason`: (Agent Accounts only) Returns the message with the `junk_reason` object    if the message is in the Junk folder.  - `raw_mime`: Returns the `grant_id`, `object`, `id`, and `raw_mime` fields for the message.")] = None,
        select: Annotated[Optional[StrictStr], Field(description="Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.")] = None,
        query_imap: Annotated[Optional[StrictBool], Field(description="(IMAP, iCloud, and Yahoo only) When `true`, Nylas queries from the IMAP server directly instead of the Nylas database.")] = None,
        shared_from: Annotated[Optional[StrictStr], Field(description="(Microsoft only) When provided, Nylas returns items that were shared from the specified email address. It also accepts grant ID. This parameter only accepts single email address or grant ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information.")] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> RESTResponseType:
        """Return a Message

        Returns the specified message.

        :param grant_id: ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token. (required)
        :type grant_id: str
        :param message_id: ID of the message to access. We recommend you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`). (required)
        :type message_id: str
        :param fields: Return the specified data for each message.   - `standard`: Returns the standard message payload.  - `include_headers`: Returns the message and its full set of headers.  - `include_basic_headers`: Returns the message with only the three RFC threading headers    (`Message-ID`, `In-Reply-To`, `References`) in the `headers` array. Use this option when you    only need to track message identity and thread relationships — payload size is significantly    smaller than `include_headers`.  - `include_tracking_options`: Returns the message and its [tracking settings](/docs/v3/email/message-tracking/).  - `include_junk_reason`: (Agent Accounts only) Returns the message with the `junk_reason` object    if the message is in the Junk folder.  - `raw_mime`: Returns the `grant_id`, `object`, `id`, and `raw_mime` fields for the message.
        :type fields: str
        :param select: Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.
        :type select: str
        :param query_imap: (IMAP, iCloud, and Yahoo only) When `true`, Nylas queries from the IMAP server directly instead of the Nylas database.
        :type query_imap: bool
        :param shared_from: (Microsoft only) When provided, Nylas returns items that were shared from the specified email address. It also accepts grant ID. This parameter only accepts single email address or grant ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information.
        :type shared_from: str
        :param _request_timeout: timeout setting for this request. If one
                                 number provided, it will be total request
                                 timeout. It can also be a pair (tuple) of
                                 (connection, read) timeouts.
        :type _request_timeout: int, tuple(int, int), optional
        :param _request_auth: set to override the auth_settings for an a single
                              request; this effectively ignores the
                              authentication in the spec for a single request.
        :type _request_auth: dict, optional
        :param _content_type: force content-type for the request.
        :type _content_type: str, Optional
        :param _headers: set to override the headers for a single
                         request; this effectively ignores the headers
                         in the spec for a single request.
        :type _headers: dict, optional
        :param _host_index: set to override the host_index for a single
                            request; this effectively ignores the host_index
                            in the spec for a single request.
        :type _host_index: int, optional
        :return: Returns the result object.
        """ # noqa: E501

        _param = self._get_messages_id_serialize(
            grant_id=grant_id,
            message_id=message_id,
            fields=fields,
            select=select,
            query_imap=query_imap,
            shared_from=shared_from,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "InlineObject32",
            '400': "Error2",
            '401': "Error9",
            '403': "Error11",
            '404': "Error10",
            '429': "Error6",
            '504': "Error1",
        }
        response_data = await self.api_client.call_api(
            *_param,
            _request_timeout=_request_timeout
        )
        return response_data.response


    @validate_call
    def get_messages_id_sync(
        self,
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.")],
        message_id: Annotated[StrictStr, Field(description="ID of the message to access. We recommend you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`).")],
        fields: Annotated[Optional[StrictStr], Field(description="Return the specified data for each message.   - `standard`: Returns the standard message payload.  - `include_headers`: Returns the message and its full set of headers.  - `include_basic_headers`: Returns the message with only the three RFC threading headers    (`Message-ID`, `In-Reply-To`, `References`) in the `headers` array. Use this option when you    only need to track message identity and thread relationships — payload size is significantly    smaller than `include_headers`.  - `include_tracking_options`: Returns the message and its [tracking settings](/docs/v3/email/message-tracking/).  - `include_junk_reason`: (Agent Accounts only) Returns the message with the `junk_reason` object    if the message is in the Junk folder.  - `raw_mime`: Returns the `grant_id`, `object`, `id`, and `raw_mime` fields for the message.")] = None,
        select: Annotated[Optional[StrictStr], Field(description="Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.")] = None,
        query_imap: Annotated[Optional[StrictBool], Field(description="(IMAP, iCloud, and Yahoo only) When `true`, Nylas queries from the IMAP server directly instead of the Nylas database.")] = None,
        shared_from: Annotated[Optional[StrictStr], Field(description="(Microsoft only) When provided, Nylas returns items that were shared from the specified email address. It also accepts grant ID. This parameter only accepts single email address or grant ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information.")] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> InlineObject32:
        """Return a Message (synchronous)

        Synchronous variant of :meth:`get_messages_id`. It calls the asynchronous
        method and blocks until it completes.
        """ # noqa: E501
        return run_sync(
            self.get_messages_id(
                grant_id=grant_id,
                message_id=message_id,
                fields=fields,
                select=select,
                query_imap=query_imap,
                shared_from=shared_from,
                _request_timeout=_request_timeout,
                _request_auth=_request_auth,
                _content_type=_content_type,
                _headers=_headers,
                _host_index=_host_index,
            )
        )


    @validate_call
    def get_messages_id_sync_with_http_info(
        self,
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.")],
        message_id: Annotated[StrictStr, Field(description="ID of the message to access. We recommend you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`).")],
        fields: Annotated[Optional[StrictStr], Field(description="Return the specified data for each message.   - `standard`: Returns the standard message payload.  - `include_headers`: Returns the message and its full set of headers.  - `include_basic_headers`: Returns the message with only the three RFC threading headers    (`Message-ID`, `In-Reply-To`, `References`) in the `headers` array. Use this option when you    only need to track message identity and thread relationships — payload size is significantly    smaller than `include_headers`.  - `include_tracking_options`: Returns the message and its [tracking settings](/docs/v3/email/message-tracking/).  - `include_junk_reason`: (Agent Accounts only) Returns the message with the `junk_reason` object    if the message is in the Junk folder.  - `raw_mime`: Returns the `grant_id`, `object`, `id`, and `raw_mime` fields for the message.")] = None,
        select: Annotated[Optional[StrictStr], Field(description="Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.")] = None,
        query_imap: Annotated[Optional[StrictBool], Field(description="(IMAP, iCloud, and Yahoo only) When `true`, Nylas queries from the IMAP server directly instead of the Nylas database.")] = None,
        shared_from: Annotated[Optional[StrictStr], Field(description="(Microsoft only) When provided, Nylas returns items that were shared from the specified email address. It also accepts grant ID. This parameter only accepts single email address or grant ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information.")] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> ApiResponse[InlineObject32]:
        """Return a Message (synchronous)

        Synchronous variant of :meth:`get_messages_id_with_http_info`. It calls the
        asynchronous method and blocks until it completes.
        """ # noqa: E501
        return run_sync(
            self.get_messages_id_with_http_info(
                grant_id=grant_id,
                message_id=message_id,
                fields=fields,
                select=select,
                query_imap=query_imap,
                shared_from=shared_from,
                _request_timeout=_request_timeout,
                _request_auth=_request_auth,
                _content_type=_content_type,
                _headers=_headers,
                _host_index=_host_index,
            )
        )


    @validate_call
    def get_messages_id_sync_without_preload_content(
        self,
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.")],
        message_id: Annotated[StrictStr, Field(description="ID of the message to access. We recommend you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`).")],
        fields: Annotated[Optional[StrictStr], Field(description="Return the specified data for each message.   - `standard`: Returns the standard message payload.  - `include_headers`: Returns the message and its full set of headers.  - `include_basic_headers`: Returns the message with only the three RFC threading headers    (`Message-ID`, `In-Reply-To`, `References`) in the `headers` array. Use this option when you    only need to track message identity and thread relationships — payload size is significantly    smaller than `include_headers`.  - `include_tracking_options`: Returns the message and its [tracking settings](/docs/v3/email/message-tracking/).  - `include_junk_reason`: (Agent Accounts only) Returns the message with the `junk_reason` object    if the message is in the Junk folder.  - `raw_mime`: Returns the `grant_id`, `object`, `id`, and `raw_mime` fields for the message.")] = None,
        select: Annotated[Optional[StrictStr], Field(description="Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.")] = None,
        query_imap: Annotated[Optional[StrictBool], Field(description="(IMAP, iCloud, and Yahoo only) When `true`, Nylas queries from the IMAP server directly instead of the Nylas database.")] = None,
        shared_from: Annotated[Optional[StrictStr], Field(description="(Microsoft only) When provided, Nylas returns items that were shared from the specified email address. It also accepts grant ID. This parameter only accepts single email address or grant ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information.")] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> RESTResponseType:
        """Return a Message (synchronous)

        Synchronous variant of :meth:`get_messages_id_without_preload_content`. It calls
        the asynchronous method and blocks until it completes.
        """ # noqa: E501
        return run_sync(
            self.get_messages_id_without_preload_content(
                grant_id=grant_id,
                message_id=message_id,
                fields=fields,
                select=select,
                query_imap=query_imap,
                shared_from=shared_from,
                _request_timeout=_request_timeout,
                _request_auth=_request_auth,
                _content_type=_content_type,
                _headers=_headers,
                _host_index=_host_index,
            )
        )


    def _get_messages_id_serialize(
        self,
        grant_id,
        message_id,
        fields,
        select,
        query_imap,
        shared_from,
        _request_auth,
        _content_type,
        _headers,
        _host_index,
    ) -> RequestSerialized:

        _host = None

        _collection_formats: Dict[str, str] = {
        }

        _path_params: Dict[str, str] = {}
        _query_params: List[Tuple[str, str]] = []
        _header_params: Dict[str, Any] = self.api_client._merge_headers(_headers)
        _form_params: List[Tuple[str, str]] = []
        _files: Dict[
            str, Union[str, bytes, List[str], List[bytes], List[Tuple[str, bytes]]]
        ] = {}
        _body_params: Optional[bytes] = None

        # process the path parameters
        if grant_id is not None:
            _path_params['grant_id'] = grant_id
        if message_id is not None:
            _path_params['message_id'] = message_id
        # process the query parameters
        if fields is not None:
            
            _query_params.append(('fields', fields))
            
        if select is not None:
            
            _query_params.append(('select', select))
            
        if query_imap is not None:
            
            _query_params.append(('query_imap', query_imap))
            
        if shared_from is not None:
            
            _query_params.append(('shared_from', shared_from))
            
        # process the header parameters
        # process the form parameters
        # process the body parameter


        # set the HTTP header `Accept`
        if not any(key.lower() == 'accept' for key in _header_params):
            _header_params['Accept'] = self.api_client.select_header_accept(
                [
                    'application/json'
                ]
            )


        # authentication setting
        _auth_settings: List[str] = [
            'ACCESS_TOKEN', 
            'NYLAS_API_KEY'
        ]

        return self.api_client.param_serialize(
            method='GET',
            resource_path='/v3/grants/{grant_id}/messages/{message_id}',
            path_params=_path_params,
            query_params=_query_params,
            header_params=_header_params,
            body=_body_params,
            post_params=_form_params,
            files=_files,
            auth_settings=_auth_settings,
            collection_formats=_collection_formats,
            _host=_host,
            _request_auth=_request_auth
        )




    @validate_call
    async def get_schedule_by_id(
        self,
        schedule_id: Annotated[StrictStr, Field(description="The ID of the scheduled message that you want to retrieve.")],
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.")],
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> InlineObject35:
        """Return a scheduled message

        Returns the specified scheduled message. You can retrieve both sent and unsent messages.

        :param schedule_id: The ID of the scheduled message that you want to retrieve. (required)
        :type schedule_id: str
        :param grant_id: ID of the grant to access. Use `/me/` to refer to the grant associated with an access token. (required)
        :type grant_id: str
        :param _request_timeout: timeout setting for this request. If one
                                 number provided, it will be total request
                                 timeout. It can also be a pair (tuple) of
                                 (connection, read) timeouts.
        :type _request_timeout: int, tuple(int, int), optional
        :param _request_auth: set to override the auth_settings for an a single
                              request; this effectively ignores the
                              authentication in the spec for a single request.
        :type _request_auth: dict, optional
        :param _content_type: force content-type for the request.
        :type _content_type: str, Optional
        :param _headers: set to override the headers for a single
                         request; this effectively ignores the headers
                         in the spec for a single request.
        :type _headers: dict, optional
        :param _host_index: set to override the host_index for a single
                            request; this effectively ignores the host_index
                            in the spec for a single request.
        :type _host_index: int, optional
        :return: Returns the result object.
        """ # noqa: E501

        _param = self._get_schedule_by_id_serialize(
            schedule_id=schedule_id,
            grant_id=grant_id,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "InlineObject35",
            '401': "Error9",
            '403': "Error11",
            '404': "Error10",
        }
        response_data = await self.api_client.call_api(
            *_param,
            _request_timeout=_request_timeout
        )
        await response_data.read()
        return self.api_client.response_deserialize(
            response_data=response_data,
            response_types_map=_response_types_map,
        ).data


    @validate_call
    async def get_schedule_by_id_with_http_info(
        self,
        schedule_id: Annotated[StrictStr, Field(description="The ID of the scheduled message that you want to retrieve.")],
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.")],
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> ApiResponse[InlineObject35]:
        """Return a scheduled message

        Returns the specified scheduled message. You can retrieve both sent and unsent messages.

        :param schedule_id: The ID of the scheduled message that you want to retrieve. (required)
        :type schedule_id: str
        :param grant_id: ID of the grant to access. Use `/me/` to refer to the grant associated with an access token. (required)
        :type grant_id: str
        :param _request_timeout: timeout setting for this request. If one
                                 number provided, it will be total request
                                 timeout. It can also be a pair (tuple) of
                                 (connection, read) timeouts.
        :type _request_timeout: int, tuple(int, int), optional
        :param _request_auth: set to override the auth_settings for an a single
                              request; this effectively ignores the
                              authentication in the spec for a single request.
        :type _request_auth: dict, optional
        :param _content_type: force content-type for the request.
        :type _content_type: str, Optional
        :param _headers: set to override the headers for a single
                         request; this effectively ignores the headers
                         in the spec for a single request.
        :type _headers: dict, optional
        :param _host_index: set to override the host_index for a single
                            request; this effectively ignores the host_index
                            in the spec for a single request.
        :type _host_index: int, optional
        :return: Returns the result object.
        """ # noqa: E501

        _param = self._get_schedule_by_id_serialize(
            schedule_id=schedule_id,
            grant_id=grant_id,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "InlineObject35",
            '401': "Error9",
            '403': "Error11",
            '404': "Error10",
        }
        response_data = await self.api_client.call_api(
            *_param,
            _request_timeout=_request_timeout
        )
        await response_data.read()
        return self.api_client.response_deserialize(
            response_data=response_data,
            response_types_map=_response_types_map,
        )


    @validate_call
    async def get_schedule_by_id_without_preload_content(
        self,
        schedule_id: Annotated[StrictStr, Field(description="The ID of the scheduled message that you want to retrieve.")],
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.")],
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> RESTResponseType:
        """Return a scheduled message

        Returns the specified scheduled message. You can retrieve both sent and unsent messages.

        :param schedule_id: The ID of the scheduled message that you want to retrieve. (required)
        :type schedule_id: str
        :param grant_id: ID of the grant to access. Use `/me/` to refer to the grant associated with an access token. (required)
        :type grant_id: str
        :param _request_timeout: timeout setting for this request. If one
                                 number provided, it will be total request
                                 timeout. It can also be a pair (tuple) of
                                 (connection, read) timeouts.
        :type _request_timeout: int, tuple(int, int), optional
        :param _request_auth: set to override the auth_settings for an a single
                              request; this effectively ignores the
                              authentication in the spec for a single request.
        :type _request_auth: dict, optional
        :param _content_type: force content-type for the request.
        :type _content_type: str, Optional
        :param _headers: set to override the headers for a single
                         request; this effectively ignores the headers
                         in the spec for a single request.
        :type _headers: dict, optional
        :param _host_index: set to override the host_index for a single
                            request; this effectively ignores the host_index
                            in the spec for a single request.
        :type _host_index: int, optional
        :return: Returns the result object.
        """ # noqa: E501

        _param = self._get_schedule_by_id_serialize(
            schedule_id=schedule_id,
            grant_id=grant_id,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "InlineObject35",
            '401': "Error9",
            '403': "Error11",
            '404': "Error10",
        }
        response_data = await self.api_client.call_api(
            *_param,
            _request_timeout=_request_timeout
        )
        return response_data.response


    @validate_call
    def get_schedule_by_id_sync(
        self,
        schedule_id: Annotated[StrictStr, Field(description="The ID of the scheduled message that you want to retrieve.")],
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.")],
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> InlineObject35:
        """Return a scheduled message (synchronous)

        Synchronous variant of :meth:`get_schedule_by_id`. It calls the asynchronous
        method and blocks until it completes.
        """ # noqa: E501
        return run_sync(
            self.get_schedule_by_id(
                schedule_id=schedule_id,
                grant_id=grant_id,
                _request_timeout=_request_timeout,
                _request_auth=_request_auth,
                _content_type=_content_type,
                _headers=_headers,
                _host_index=_host_index,
            )
        )


    @validate_call
    def get_schedule_by_id_sync_with_http_info(
        self,
        schedule_id: Annotated[StrictStr, Field(description="The ID of the scheduled message that you want to retrieve.")],
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.")],
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> ApiResponse[InlineObject35]:
        """Return a scheduled message (synchronous)

        Synchronous variant of :meth:`get_schedule_by_id_with_http_info`. It calls the
        asynchronous method and blocks until it completes.
        """ # noqa: E501
        return run_sync(
            self.get_schedule_by_id_with_http_info(
                schedule_id=schedule_id,
                grant_id=grant_id,
                _request_timeout=_request_timeout,
                _request_auth=_request_auth,
                _content_type=_content_type,
                _headers=_headers,
                _host_index=_host_index,
            )
        )


    @validate_call
    def get_schedule_by_id_sync_without_preload_content(
        self,
        schedule_id: Annotated[StrictStr, Field(description="The ID of the scheduled message that you want to retrieve.")],
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.")],
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> RESTResponseType:
        """Return a scheduled message (synchronous)

        Synchronous variant of :meth:`get_schedule_by_id_without_preload_content`. It calls
        the asynchronous method and blocks until it completes.
        """ # noqa: E501
        return run_sync(
            self.get_schedule_by_id_without_preload_content(
                schedule_id=schedule_id,
                grant_id=grant_id,
                _request_timeout=_request_timeout,
                _request_auth=_request_auth,
                _content_type=_content_type,
                _headers=_headers,
                _host_index=_host_index,
            )
        )


    def _get_schedule_by_id_serialize(
        self,
        schedule_id,
        grant_id,
        _request_auth,
        _content_type,
        _headers,
        _host_index,
    ) -> RequestSerialized:

        _host = None

        _collection_formats: Dict[str, str] = {
        }

        _path_params: Dict[str, str] = {}
        _query_params: List[Tuple[str, str]] = []
        _header_params: Dict[str, Any] = self.api_client._merge_headers(_headers)
        _form_params: List[Tuple[str, str]] = []
        _files: Dict[
            str, Union[str, bytes, List[str], List[bytes], List[Tuple[str, bytes]]]
        ] = {}
        _body_params: Optional[bytes] = None

        # process the path parameters
        if schedule_id is not None:
            _path_params['scheduleId'] = schedule_id
        if grant_id is not None:
            _path_params['grant_id'] = grant_id
        # process the query parameters
        # process the header parameters
        # process the form parameters
        # process the body parameter


        # set the HTTP header `Accept`
        if not any(key.lower() == 'accept' for key in _header_params):
            _header_params['Accept'] = self.api_client.select_header_accept(
                [
                    'application/json'
                ]
            )


        # authentication setting
        _auth_settings: List[str] = [
            'ACCESS_TOKEN', 
            'NYLAS_API_KEY'
        ]

        return self.api_client.param_serialize(
            method='GET',
            resource_path='/v3/grants/{grant_id}/messages/schedules/{scheduleId}',
            path_params=_path_params,
            query_params=_query_params,
            header_params=_header_params,
            body=_body_params,
            post_params=_form_params,
            files=_files,
            auth_settings=_auth_settings,
            collection_formats=_collection_formats,
            _host=_host,
            _request_auth=_request_auth
        )




    @validate_call
    async def get_schedules(
        self,
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.")],
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> InlineObject34:
        """Return scheduled messages

        Returns a list of scheduled messages. You can retrieve both sent and unsent messages.

        :param grant_id: ID of the grant to access. Use `/me/` to refer to the grant associated with an access token. (required)
        :type grant_id: str
        :param _request_timeout: timeout setting for this request. If one
                                 number provided, it will be total request
                                 timeout. It can also be a pair (tuple) of
                                 (connection, read) timeouts.
        :type _request_timeout: int, tuple(int, int), optional
        :param _request_auth: set to override the auth_settings for an a single
                              request; this effectively ignores the
                              authentication in the spec for a single request.
        :type _request_auth: dict, optional
        :param _content_type: force content-type for the request.
        :type _content_type: str, Optional
        :param _headers: set to override the headers for a single
                         request; this effectively ignores the headers
                         in the spec for a single request.
        :type _headers: dict, optional
        :param _host_index: set to override the host_index for a single
                            request; this effectively ignores the host_index
                            in the spec for a single request.
        :type _host_index: int, optional
        :return: Returns the result object.
        """ # noqa: E501

        _param = self._get_schedules_serialize(
            grant_id=grant_id,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "InlineObject34",
            '400': "Error2",
            '401': "Error9",
            '403': "Error11",
            '429': "Error6",
        }
        response_data = await self.api_client.call_api(
            *_param,
            _request_timeout=_request_timeout
        )
        await response_data.read()
        return self.api_client.response_deserialize(
            response_data=response_data,
            response_types_map=_response_types_map,
        ).data


    @validate_call
    async def get_schedules_with_http_info(
        self,
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.")],
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> ApiResponse[InlineObject34]:
        """Return scheduled messages

        Returns a list of scheduled messages. You can retrieve both sent and unsent messages.

        :param grant_id: ID of the grant to access. Use `/me/` to refer to the grant associated with an access token. (required)
        :type grant_id: str
        :param _request_timeout: timeout setting for this request. If one
                                 number provided, it will be total request
                                 timeout. It can also be a pair (tuple) of
                                 (connection, read) timeouts.
        :type _request_timeout: int, tuple(int, int), optional
        :param _request_auth: set to override the auth_settings for an a single
                              request; this effectively ignores the
                              authentication in the spec for a single request.
        :type _request_auth: dict, optional
        :param _content_type: force content-type for the request.
        :type _content_type: str, Optional
        :param _headers: set to override the headers for a single
                         request; this effectively ignores the headers
                         in the spec for a single request.
        :type _headers: dict, optional
        :param _host_index: set to override the host_index for a single
                            request; this effectively ignores the host_index
                            in the spec for a single request.
        :type _host_index: int, optional
        :return: Returns the result object.
        """ # noqa: E501

        _param = self._get_schedules_serialize(
            grant_id=grant_id,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "InlineObject34",
            '400': "Error2",
            '401': "Error9",
            '403': "Error11",
            '429': "Error6",
        }
        response_data = await self.api_client.call_api(
            *_param,
            _request_timeout=_request_timeout
        )
        await response_data.read()
        return self.api_client.response_deserialize(
            response_data=response_data,
            response_types_map=_response_types_map,
        )


    @validate_call
    async def get_schedules_without_preload_content(
        self,
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.")],
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> RESTResponseType:
        """Return scheduled messages

        Returns a list of scheduled messages. You can retrieve both sent and unsent messages.

        :param grant_id: ID of the grant to access. Use `/me/` to refer to the grant associated with an access token. (required)
        :type grant_id: str
        :param _request_timeout: timeout setting for this request. If one
                                 number provided, it will be total request
                                 timeout. It can also be a pair (tuple) of
                                 (connection, read) timeouts.
        :type _request_timeout: int, tuple(int, int), optional
        :param _request_auth: set to override the auth_settings for an a single
                              request; this effectively ignores the
                              authentication in the spec for a single request.
        :type _request_auth: dict, optional
        :param _content_type: force content-type for the request.
        :type _content_type: str, Optional
        :param _headers: set to override the headers for a single
                         request; this effectively ignores the headers
                         in the spec for a single request.
        :type _headers: dict, optional
        :param _host_index: set to override the host_index for a single
                            request; this effectively ignores the host_index
                            in the spec for a single request.
        :type _host_index: int, optional
        :return: Returns the result object.
        """ # noqa: E501

        _param = self._get_schedules_serialize(
            grant_id=grant_id,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "InlineObject34",
            '400': "Error2",
            '401': "Error9",
            '403': "Error11",
            '429': "Error6",
        }
        response_data = await self.api_client.call_api(
            *_param,
            _request_timeout=_request_timeout
        )
        return response_data.response


    @validate_call
    def get_schedules_sync(
        self,
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.")],
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> InlineObject34:
        """Return scheduled messages (synchronous)

        Synchronous variant of :meth:`get_schedules`. It calls the asynchronous
        method and blocks until it completes.
        """ # noqa: E501
        return run_sync(
            self.get_schedules(
                grant_id=grant_id,
                _request_timeout=_request_timeout,
                _request_auth=_request_auth,
                _content_type=_content_type,
                _headers=_headers,
                _host_index=_host_index,
            )
        )


    @validate_call
    def get_schedules_sync_with_http_info(
        self,
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.")],
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> ApiResponse[InlineObject34]:
        """Return scheduled messages (synchronous)

        Synchronous variant of :meth:`get_schedules_with_http_info`. It calls the
        asynchronous method and blocks until it completes.
        """ # noqa: E501
        return run_sync(
            self.get_schedules_with_http_info(
                grant_id=grant_id,
                _request_timeout=_request_timeout,
                _request_auth=_request_auth,
                _content_type=_content_type,
                _headers=_headers,
                _host_index=_host_index,
            )
        )


    @validate_call
    def get_schedules_sync_without_preload_content(
        self,
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.")],
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> RESTResponseType:
        """Return scheduled messages (synchronous)

        Synchronous variant of :meth:`get_schedules_without_preload_content`. It calls
        the asynchronous method and blocks until it completes.
        """ # noqa: E501
        return run_sync(
            self.get_schedules_without_preload_content(
                grant_id=grant_id,
                _request_timeout=_request_timeout,
                _request_auth=_request_auth,
                _content_type=_content_type,
                _headers=_headers,
                _host_index=_host_index,
            )
        )


    def _get_schedules_serialize(
        self,
        grant_id,
        _request_auth,
        _content_type,
        _headers,
        _host_index,
    ) -> RequestSerialized:

        _host = None

        _collection_formats: Dict[str, str] = {
        }

        _path_params: Dict[str, str] = {}
        _query_params: List[Tuple[str, str]] = []
        _header_params: Dict[str, Any] = self.api_client._merge_headers(_headers)
        _form_params: List[Tuple[str, str]] = []
        _files: Dict[
            str, Union[str, bytes, List[str], List[bytes], List[Tuple[str, bytes]]]
        ] = {}
        _body_params: Optional[bytes] = None

        # process the path parameters
        if grant_id is not None:
            _path_params['grant_id'] = grant_id
        # process the query parameters
        # process the header parameters
        # process the form parameters
        # process the body parameter


        # set the HTTP header `Accept`
        if not any(key.lower() == 'accept' for key in _header_params):
            _header_params['Accept'] = self.api_client.select_header_accept(
                [
                    'application/json'
                ]
            )


        # authentication setting
        _auth_settings: List[str] = [
            'ACCESS_TOKEN', 
            'NYLAS_API_KEY'
        ]

        return self.api_client.param_serialize(
            method='GET',
            resource_path='/v3/grants/{grant_id}/messages/schedules',
            path_params=_path_params,
            query_params=_query_params,
            header_params=_header_params,
            body=_body_params,
            post_params=_form_params,
            files=_files,
            auth_settings=_auth_settings,
            collection_formats=_collection_formats,
            _host=_host,
            _request_auth=_request_auth
        )




    @validate_call
    async def put_messages_id(
        self,
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.")],
        message_id: Annotated[StrictStr, Field(description="ID of the message to access. We recommend you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`).")],
        select: Annotated[Optional[StrictStr], Field(description="Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.")] = None,
        query_imap: Annotated[Optional[StrictBool], Field(description="(IMAP, iCloud, and Yahoo only) When `true`, Nylas queries from the IMAP server directly instead of the Nylas database.")] = None,
        shared_from: Annotated[Optional[StrictStr], Field(description="(Microsoft only) When provided, Nylas returns items that were shared from the specified email address. It also accepts grant ID. This parameter only accepts single email address or grant ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information.")] = None,
        message_update_payload: Optional[MessageUpdatePayload] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> InlineObject32:
        """Update message attributes

        Updates the attributes (folders, stars, read/unread status, and so on) for the specified email message.  When you make a `PUT` request, Nylas replaces all data in the nested object with the information included in your request. For more information, see [Updating objects](/docs/reference/api/#updating-objects).

        :param grant_id: ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token. (required)
        :type grant_id: str
        :param message_id: ID of the message to access. We recommend you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`). (required)
        :type message_id: str
        :param select: Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.
        :type select: str
        :param query_imap: (IMAP, iCloud, and Yahoo only) When `true`, Nylas queries from the IMAP server directly instead of the Nylas database.
        :type query_imap: bool
        :param shared_from: (Microsoft only) When provided, Nylas returns items that were shared from the specified email address. It also accepts grant ID. This parameter only accepts single email address or grant ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information.
        :type shared_from: str
        :param message_update_payload:
        :type message_update_payload: MessageUpdatePayload
        :param _request_timeout: timeout setting for this request. If one
                                 number provided, it will be total request
                                 timeout. It can also be a pair (tuple) of
                                 (connection, read) timeouts.
        :type _request_timeout: int, tuple(int, int), optional
        :param _request_auth: set to override the auth_settings for an a single
                              request; this effectively ignores the
                              authentication in the spec for a single request.
        :type _request_auth: dict, optional
        :param _content_type: force content-type for the request.
        :type _content_type: str, Optional
        :param _headers: set to override the headers for a single
                         request; this effectively ignores the headers
                         in the spec for a single request.
        :type _headers: dict, optional
        :param _host_index: set to override the host_index for a single
                            request; this effectively ignores the host_index
                            in the spec for a single request.
        :type _host_index: int, optional
        :return: Returns the result object.
        """ # noqa: E501

        _param = self._put_messages_id_serialize(
            grant_id=grant_id,
            message_id=message_id,
            select=select,
            query_imap=query_imap,
            shared_from=shared_from,
            message_update_payload=message_update_payload,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "InlineObject32",
            '400': "Error2",
            '401': "Error9",
            '403': "Error11",
            '404': "Error10",
            '429': "Error6",
            '504': "Error1",
        }
        response_data = await self.api_client.call_api(
            *_param,
            _request_timeout=_request_timeout
        )
        await response_data.read()
        return self.api_client.response_deserialize(
            response_data=response_data,
            response_types_map=_response_types_map,
        ).data


    @validate_call
    async def put_messages_id_with_http_info(
        self,
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.")],
        message_id: Annotated[StrictStr, Field(description="ID of the message to access. We recommend you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`).")],
        select: Annotated[Optional[StrictStr], Field(description="Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.")] = None,
        query_imap: Annotated[Optional[StrictBool], Field(description="(IMAP, iCloud, and Yahoo only) When `true`, Nylas queries from the IMAP server directly instead of the Nylas database.")] = None,
        shared_from: Annotated[Optional[StrictStr], Field(description="(Microsoft only) When provided, Nylas returns items that were shared from the specified email address. It also accepts grant ID. This parameter only accepts single email address or grant ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information.")] = None,
        message_update_payload: Optional[MessageUpdatePayload] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> ApiResponse[InlineObject32]:
        """Update message attributes

        Updates the attributes (folders, stars, read/unread status, and so on) for the specified email message.  When you make a `PUT` request, Nylas replaces all data in the nested object with the information included in your request. For more information, see [Updating objects](/docs/reference/api/#updating-objects).

        :param grant_id: ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token. (required)
        :type grant_id: str
        :param message_id: ID of the message to access. We recommend you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`). (required)
        :type message_id: str
        :param select: Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.
        :type select: str
        :param query_imap: (IMAP, iCloud, and Yahoo only) When `true`, Nylas queries from the IMAP server directly instead of the Nylas database.
        :type query_imap: bool
        :param shared_from: (Microsoft only) When provided, Nylas returns items that were shared from the specified email address. It also accepts grant ID. This parameter only accepts single email address or grant ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information.
        :type shared_from: str
        :param message_update_payload:
        :type message_update_payload: MessageUpdatePayload
        :param _request_timeout: timeout setting for this request. If one
                                 number provided, it will be total request
                                 timeout. It can also be a pair (tuple) of
                                 (connection, read) timeouts.
        :type _request_timeout: int, tuple(int, int), optional
        :param _request_auth: set to override the auth_settings for an a single
                              request; this effectively ignores the
                              authentication in the spec for a single request.
        :type _request_auth: dict, optional
        :param _content_type: force content-type for the request.
        :type _content_type: str, Optional
        :param _headers: set to override the headers for a single
                         request; this effectively ignores the headers
                         in the spec for a single request.
        :type _headers: dict, optional
        :param _host_index: set to override the host_index for a single
                            request; this effectively ignores the host_index
                            in the spec for a single request.
        :type _host_index: int, optional
        :return: Returns the result object.
        """ # noqa: E501

        _param = self._put_messages_id_serialize(
            grant_id=grant_id,
            message_id=message_id,
            select=select,
            query_imap=query_imap,
            shared_from=shared_from,
            message_update_payload=message_update_payload,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "InlineObject32",
            '400': "Error2",
            '401': "Error9",
            '403': "Error11",
            '404': "Error10",
            '429': "Error6",
            '504': "Error1",
        }
        response_data = await self.api_client.call_api(
            *_param,
            _request_timeout=_request_timeout
        )
        await response_data.read()
        return self.api_client.response_deserialize(
            response_data=response_data,
            response_types_map=_response_types_map,
        )


    @validate_call
    async def put_messages_id_without_preload_content(
        self,
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.")],
        message_id: Annotated[StrictStr, Field(description="ID of the message to access. We recommend you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`).")],
        select: Annotated[Optional[StrictStr], Field(description="Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.")] = None,
        query_imap: Annotated[Optional[StrictBool], Field(description="(IMAP, iCloud, and Yahoo only) When `true`, Nylas queries from the IMAP server directly instead of the Nylas database.")] = None,
        shared_from: Annotated[Optional[StrictStr], Field(description="(Microsoft only) When provided, Nylas returns items that were shared from the specified email address. It also accepts grant ID. This parameter only accepts single email address or grant ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information.")] = None,
        message_update_payload: Optional[MessageUpdatePayload] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> RESTResponseType:
        """Update message attributes

        Updates the attributes (folders, stars, read/unread status, and so on) for the specified email message.  When you make a `PUT` request, Nylas replaces all data in the nested object with the information included in your request. For more information, see [Updating objects](/docs/reference/api/#updating-objects).

        :param grant_id: ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token. (required)
        :type grant_id: str
        :param message_id: ID of the message to access. We recommend you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`). (required)
        :type message_id: str
        :param select: Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.
        :type select: str
        :param query_imap: (IMAP, iCloud, and Yahoo only) When `true`, Nylas queries from the IMAP server directly instead of the Nylas database.
        :type query_imap: bool
        :param shared_from: (Microsoft only) When provided, Nylas returns items that were shared from the specified email address. It also accepts grant ID. This parameter only accepts single email address or grant ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information.
        :type shared_from: str
        :param message_update_payload:
        :type message_update_payload: MessageUpdatePayload
        :param _request_timeout: timeout setting for this request. If one
                                 number provided, it will be total request
                                 timeout. It can also be a pair (tuple) of
                                 (connection, read) timeouts.
        :type _request_timeout: int, tuple(int, int), optional
        :param _request_auth: set to override the auth_settings for an a single
                              request; this effectively ignores the
                              authentication in the spec for a single request.
        :type _request_auth: dict, optional
        :param _content_type: force content-type for the request.
        :type _content_type: str, Optional
        :param _headers: set to override the headers for a single
                         request; this effectively ignores the headers
                         in the spec for a single request.
        :type _headers: dict, optional
        :param _host_index: set to override the host_index for a single
                            request; this effectively ignores the host_index
                            in the spec for a single request.
        :type _host_index: int, optional
        :return: Returns the result object.
        """ # noqa: E501

        _param = self._put_messages_id_serialize(
            grant_id=grant_id,
            message_id=message_id,
            select=select,
            query_imap=query_imap,
            shared_from=shared_from,
            message_update_payload=message_update_payload,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "InlineObject32",
            '400': "Error2",
            '401': "Error9",
            '403': "Error11",
            '404': "Error10",
            '429': "Error6",
            '504': "Error1",
        }
        response_data = await self.api_client.call_api(
            *_param,
            _request_timeout=_request_timeout
        )
        return response_data.response


    @validate_call
    def put_messages_id_sync(
        self,
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.")],
        message_id: Annotated[StrictStr, Field(description="ID of the message to access. We recommend you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`).")],
        select: Annotated[Optional[StrictStr], Field(description="Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.")] = None,
        query_imap: Annotated[Optional[StrictBool], Field(description="(IMAP, iCloud, and Yahoo only) When `true`, Nylas queries from the IMAP server directly instead of the Nylas database.")] = None,
        shared_from: Annotated[Optional[StrictStr], Field(description="(Microsoft only) When provided, Nylas returns items that were shared from the specified email address. It also accepts grant ID. This parameter only accepts single email address or grant ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information.")] = None,
        message_update_payload: Optional[MessageUpdatePayload] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> InlineObject32:
        """Update message attributes (synchronous)

        Synchronous variant of :meth:`put_messages_id`. It calls the asynchronous
        method and blocks until it completes.
        """ # noqa: E501
        return run_sync(
            self.put_messages_id(
                grant_id=grant_id,
                message_id=message_id,
                select=select,
                query_imap=query_imap,
                shared_from=shared_from,
                message_update_payload=message_update_payload,
                _request_timeout=_request_timeout,
                _request_auth=_request_auth,
                _content_type=_content_type,
                _headers=_headers,
                _host_index=_host_index,
            )
        )


    @validate_call
    def put_messages_id_sync_with_http_info(
        self,
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.")],
        message_id: Annotated[StrictStr, Field(description="ID of the message to access. We recommend you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`).")],
        select: Annotated[Optional[StrictStr], Field(description="Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.")] = None,
        query_imap: Annotated[Optional[StrictBool], Field(description="(IMAP, iCloud, and Yahoo only) When `true`, Nylas queries from the IMAP server directly instead of the Nylas database.")] = None,
        shared_from: Annotated[Optional[StrictStr], Field(description="(Microsoft only) When provided, Nylas returns items that were shared from the specified email address. It also accepts grant ID. This parameter only accepts single email address or grant ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information.")] = None,
        message_update_payload: Optional[MessageUpdatePayload] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> ApiResponse[InlineObject32]:
        """Update message attributes (synchronous)

        Synchronous variant of :meth:`put_messages_id_with_http_info`. It calls the
        asynchronous method and blocks until it completes.
        """ # noqa: E501
        return run_sync(
            self.put_messages_id_with_http_info(
                grant_id=grant_id,
                message_id=message_id,
                select=select,
                query_imap=query_imap,
                shared_from=shared_from,
                message_update_payload=message_update_payload,
                _request_timeout=_request_timeout,
                _request_auth=_request_auth,
                _content_type=_content_type,
                _headers=_headers,
                _host_index=_host_index,
            )
        )


    @validate_call
    def put_messages_id_sync_without_preload_content(
        self,
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.")],
        message_id: Annotated[StrictStr, Field(description="ID of the message to access. We recommend you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`).")],
        select: Annotated[Optional[StrictStr], Field(description="Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.")] = None,
        query_imap: Annotated[Optional[StrictBool], Field(description="(IMAP, iCloud, and Yahoo only) When `true`, Nylas queries from the IMAP server directly instead of the Nylas database.")] = None,
        shared_from: Annotated[Optional[StrictStr], Field(description="(Microsoft only) When provided, Nylas returns items that were shared from the specified email address. It also accepts grant ID. This parameter only accepts single email address or grant ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information.")] = None,
        message_update_payload: Optional[MessageUpdatePayload] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> RESTResponseType:
        """Update message attributes (synchronous)

        Synchronous variant of :meth:`put_messages_id_without_preload_content`. It calls
        the asynchronous method and blocks until it completes.
        """ # noqa: E501
        return run_sync(
            self.put_messages_id_without_preload_content(
                grant_id=grant_id,
                message_id=message_id,
                select=select,
                query_imap=query_imap,
                shared_from=shared_from,
                message_update_payload=message_update_payload,
                _request_timeout=_request_timeout,
                _request_auth=_request_auth,
                _content_type=_content_type,
                _headers=_headers,
                _host_index=_host_index,
            )
        )


    def _put_messages_id_serialize(
        self,
        grant_id,
        message_id,
        select,
        query_imap,
        shared_from,
        message_update_payload,
        _request_auth,
        _content_type,
        _headers,
        _host_index,
    ) -> RequestSerialized:

        _host = None

        _collection_formats: Dict[str, str] = {
        }

        _path_params: Dict[str, str] = {}
        _query_params: List[Tuple[str, str]] = []
        _header_params: Dict[str, Any] = self.api_client._merge_headers(_headers)
        _form_params: List[Tuple[str, str]] = []
        _files: Dict[
            str, Union[str, bytes, List[str], List[bytes], List[Tuple[str, bytes]]]
        ] = {}
        _body_params: Optional[bytes] = None

        # process the path parameters
        if grant_id is not None:
            _path_params['grant_id'] = grant_id
        if message_id is not None:
            _path_params['message_id'] = message_id
        # process the query parameters
        if select is not None:
            
            _query_params.append(('select', select))
            
        if query_imap is not None:
            
            _query_params.append(('query_imap', query_imap))
            
        if shared_from is not None:
            
            _query_params.append(('shared_from', shared_from))
            
        # process the header parameters
        # process the form parameters
        # process the body parameter
        if message_update_payload is not None:
            _body_params = message_update_payload


        # set the HTTP header `Accept`
        if not any(key.lower() == 'accept' for key in _header_params):
            _header_params['Accept'] = self.api_client.select_header_accept(
                [
                    'application/json'
                ]
            )

        # set the HTTP header `Content-Type`
        if _content_type:
            self.api_client._set_header(_header_params, 'Content-Type', _content_type)
        else:
            _default_content_type = (
                self.api_client.select_header_content_type(
                    [
                        'application/json'
                    ]
                )
            )
            if _default_content_type is not None:
                self.api_client._set_header(_header_params, 'Content-Type', _default_content_type)

        # authentication setting
        _auth_settings: List[str] = [
            'ACCESS_TOKEN', 
            'NYLAS_API_KEY'
        ]

        return self.api_client.param_serialize(
            method='PUT',
            resource_path='/v3/grants/{grant_id}/messages/{message_id}',
            path_params=_path_params,
            query_params=_query_params,
            header_params=_header_params,
            body=_body_params,
            post_params=_form_params,
            files=_files,
            auth_settings=_auth_settings,
            collection_formats=_collection_formats,
            _host=_host,
            _request_auth=_request_auth
        )




    @validate_call
    async def send_message(
        self,
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.")],
        fields: Annotated[Optional[StrictStr], Field(description="Include message headers in the send response. Headers are returned in the same `headers` array format as [Get Message](/docs/reference/api/messages/get-messages-id/) responses. If you omit `fields`, Nylas returns the standard send response without a `headers` array.  - `include_headers`: Returns the full set of headers on the response. - `include_basic_headers`: Returns only the three RFC threading headers (`Message-ID`,   `In-Reply-To`, `References`). Use this option when you only need to track message identity   and thread relationships — payload size is significantly smaller than `include_headers`.  Supported on **synchronous** send only. You can't use `fields` with `send_at`: a scheduled send request that includes `fields` returns a `400` error. The parameter has no effect when an Agent Account send is [queued](/docs/v3/agent-accounts/send-limits/#send-queueing) and returns `202`.  For provider support details, see [Using email headers and MIME data](/docs/v3/email/headers-mime-data/#provider-support).")] = None,
        idempotency_key: Annotated[Optional[Annotated[str, Field(strict=True, max_length=256)]], Field(description="A unique, client-generated key (max 256 characters) that lets you safely retry this send request without sending duplicate emails. Nylas caches the response (success or error) for 1 hour, scoped per grant. A retry with the same key and payload returns the cached response with the `Idempotent-Response: true` header set. See [Idempotent send requests](/docs/v3/email/idempotent-send/) for the full retry behavior and error responses.")] = None,
        send_message_request: Optional[SendMessageRequest] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> InlineObject:
        """Send a Message

        Sends the specified message. If you want to send the message immediately, omit the `send_at` field from your request. If you want to schedule it to be sent later, set `send_at` to the time you want to send the message, in seconds using the Unix timestamp format.  For more information about scheduling messages, see [Schedule messages to send in the future](/docs/v3/email/scheduled-send/).  To use a custom hostname for link click or message open tracking, provide `tracking_options.domain_name`. Nylas validates that the authenticated organization owns an active certificate for the hostname. If you omit the field, Nylas uses its regional tracking hostname. Scheduled sends validate an explicit custom hostname when you create the schedule and revalidate it immediately before delivery. If the hostname is no longer eligible, the scheduled send fails without falling back to a Nylas hostname.  (Google and Microsoft Graph only) When scheduling a message, you can set `use_draft` to `true` to save the message in the user's Drafts folder until it's sent.  Nylas also supports sending raw MIME messages. For more information, see [Send messages with MIME data](/docs/v3/email/headers-mime-data/#send-messages-with-mime-data).  ### Queued sends on Agent Accounts  When an Agent Account sends faster than its [per-second rate limit](/docs/v3/agent-accounts/send-limits/#per-second-send-rate-limit), Nylas can queue the message instead of rejecting it, and returns `202 Accepted` with the same message object. Queued messages are sent in order, usually within seconds. A message at the back of a full queue can take up to 90 seconds. A queued response never includes the `headers` array, so `fields=include_headers` and `fields=include_basic_headers` have no effect on it. Subscribe to `message.delivered` to confirm that a queued message went out, and to `message.send_failed` to learn if it couldn't be sent. See [Send queueing](/docs/v3/agent-accounts/send-limits/#send-queueing).  ### Limitations  Microsoft Graph and iCloud don't support the `List-Unsubscribe-Post` or `List-Unsubscribe` headers.

        :param grant_id: ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token. (required)
        :type grant_id: str
        :param fields: Include message headers in the send response. Headers are returned in the same `headers` array format as [Get Message](/docs/reference/api/messages/get-messages-id/) responses. If you omit `fields`, Nylas returns the standard send response without a `headers` array.  - `include_headers`: Returns the full set of headers on the response. - `include_basic_headers`: Returns only the three RFC threading headers (`Message-ID`,   `In-Reply-To`, `References`). Use this option when you only need to track message identity   and thread relationships — payload size is significantly smaller than `include_headers`.  Supported on **synchronous** send only. You can't use `fields` with `send_at`: a scheduled send request that includes `fields` returns a `400` error. The parameter has no effect when an Agent Account send is [queued](/docs/v3/agent-accounts/send-limits/#send-queueing) and returns `202`.  For provider support details, see [Using email headers and MIME data](/docs/v3/email/headers-mime-data/#provider-support).
        :type fields: str
        :param idempotency_key: A unique, client-generated key (max 256 characters) that lets you safely retry this send request without sending duplicate emails. Nylas caches the response (success or error) for 1 hour, scoped per grant. A retry with the same key and payload returns the cached response with the `Idempotent-Response: true` header set. See [Idempotent send requests](/docs/v3/email/idempotent-send/) for the full retry behavior and error responses.
        :type idempotency_key: str
        :param send_message_request:
        :type send_message_request: SendMessageRequest
        :param _request_timeout: timeout setting for this request. If one
                                 number provided, it will be total request
                                 timeout. It can also be a pair (tuple) of
                                 (connection, read) timeouts.
        :type _request_timeout: int, tuple(int, int), optional
        :param _request_auth: set to override the auth_settings for an a single
                              request; this effectively ignores the
                              authentication in the spec for a single request.
        :type _request_auth: dict, optional
        :param _content_type: force content-type for the request.
        :type _content_type: str, Optional
        :param _headers: set to override the headers for a single
                         request; this effectively ignores the headers
                         in the spec for a single request.
        :type _headers: dict, optional
        :param _host_index: set to override the host_index for a single
                            request; this effectively ignores the host_index
                            in the spec for a single request.
        :type _host_index: int, optional
        :return: Returns the result object.
        """ # noqa: E501

        _param = self._send_message_serialize(
            grant_id=grant_id,
            fields=fields,
            idempotency_key=idempotency_key,
            send_message_request=send_message_request,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "InlineObject",
            '202': "InlineObject",
            '400': "Error2",
            '401': "Error9",
            '403': "Error11",
            '404': "Error10",
            '409': "Error1",
            '429': "Error6",
            '504': "Error1",
        }
        response_data = await self.api_client.call_api(
            *_param,
            _request_timeout=_request_timeout
        )
        await response_data.read()
        return self.api_client.response_deserialize(
            response_data=response_data,
            response_types_map=_response_types_map,
        ).data


    @validate_call
    async def send_message_with_http_info(
        self,
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.")],
        fields: Annotated[Optional[StrictStr], Field(description="Include message headers in the send response. Headers are returned in the same `headers` array format as [Get Message](/docs/reference/api/messages/get-messages-id/) responses. If you omit `fields`, Nylas returns the standard send response without a `headers` array.  - `include_headers`: Returns the full set of headers on the response. - `include_basic_headers`: Returns only the three RFC threading headers (`Message-ID`,   `In-Reply-To`, `References`). Use this option when you only need to track message identity   and thread relationships — payload size is significantly smaller than `include_headers`.  Supported on **synchronous** send only. You can't use `fields` with `send_at`: a scheduled send request that includes `fields` returns a `400` error. The parameter has no effect when an Agent Account send is [queued](/docs/v3/agent-accounts/send-limits/#send-queueing) and returns `202`.  For provider support details, see [Using email headers and MIME data](/docs/v3/email/headers-mime-data/#provider-support).")] = None,
        idempotency_key: Annotated[Optional[Annotated[str, Field(strict=True, max_length=256)]], Field(description="A unique, client-generated key (max 256 characters) that lets you safely retry this send request without sending duplicate emails. Nylas caches the response (success or error) for 1 hour, scoped per grant. A retry with the same key and payload returns the cached response with the `Idempotent-Response: true` header set. See [Idempotent send requests](/docs/v3/email/idempotent-send/) for the full retry behavior and error responses.")] = None,
        send_message_request: Optional[SendMessageRequest] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> ApiResponse[InlineObject]:
        """Send a Message

        Sends the specified message. If you want to send the message immediately, omit the `send_at` field from your request. If you want to schedule it to be sent later, set `send_at` to the time you want to send the message, in seconds using the Unix timestamp format.  For more information about scheduling messages, see [Schedule messages to send in the future](/docs/v3/email/scheduled-send/).  To use a custom hostname for link click or message open tracking, provide `tracking_options.domain_name`. Nylas validates that the authenticated organization owns an active certificate for the hostname. If you omit the field, Nylas uses its regional tracking hostname. Scheduled sends validate an explicit custom hostname when you create the schedule and revalidate it immediately before delivery. If the hostname is no longer eligible, the scheduled send fails without falling back to a Nylas hostname.  (Google and Microsoft Graph only) When scheduling a message, you can set `use_draft` to `true` to save the message in the user's Drafts folder until it's sent.  Nylas also supports sending raw MIME messages. For more information, see [Send messages with MIME data](/docs/v3/email/headers-mime-data/#send-messages-with-mime-data).  ### Queued sends on Agent Accounts  When an Agent Account sends faster than its [per-second rate limit](/docs/v3/agent-accounts/send-limits/#per-second-send-rate-limit), Nylas can queue the message instead of rejecting it, and returns `202 Accepted` with the same message object. Queued messages are sent in order, usually within seconds. A message at the back of a full queue can take up to 90 seconds. A queued response never includes the `headers` array, so `fields=include_headers` and `fields=include_basic_headers` have no effect on it. Subscribe to `message.delivered` to confirm that a queued message went out, and to `message.send_failed` to learn if it couldn't be sent. See [Send queueing](/docs/v3/agent-accounts/send-limits/#send-queueing).  ### Limitations  Microsoft Graph and iCloud don't support the `List-Unsubscribe-Post` or `List-Unsubscribe` headers.

        :param grant_id: ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token. (required)
        :type grant_id: str
        :param fields: Include message headers in the send response. Headers are returned in the same `headers` array format as [Get Message](/docs/reference/api/messages/get-messages-id/) responses. If you omit `fields`, Nylas returns the standard send response without a `headers` array.  - `include_headers`: Returns the full set of headers on the response. - `include_basic_headers`: Returns only the three RFC threading headers (`Message-ID`,   `In-Reply-To`, `References`). Use this option when you only need to track message identity   and thread relationships — payload size is significantly smaller than `include_headers`.  Supported on **synchronous** send only. You can't use `fields` with `send_at`: a scheduled send request that includes `fields` returns a `400` error. The parameter has no effect when an Agent Account send is [queued](/docs/v3/agent-accounts/send-limits/#send-queueing) and returns `202`.  For provider support details, see [Using email headers and MIME data](/docs/v3/email/headers-mime-data/#provider-support).
        :type fields: str
        :param idempotency_key: A unique, client-generated key (max 256 characters) that lets you safely retry this send request without sending duplicate emails. Nylas caches the response (success or error) for 1 hour, scoped per grant. A retry with the same key and payload returns the cached response with the `Idempotent-Response: true` header set. See [Idempotent send requests](/docs/v3/email/idempotent-send/) for the full retry behavior and error responses.
        :type idempotency_key: str
        :param send_message_request:
        :type send_message_request: SendMessageRequest
        :param _request_timeout: timeout setting for this request. If one
                                 number provided, it will be total request
                                 timeout. It can also be a pair (tuple) of
                                 (connection, read) timeouts.
        :type _request_timeout: int, tuple(int, int), optional
        :param _request_auth: set to override the auth_settings for an a single
                              request; this effectively ignores the
                              authentication in the spec for a single request.
        :type _request_auth: dict, optional
        :param _content_type: force content-type for the request.
        :type _content_type: str, Optional
        :param _headers: set to override the headers for a single
                         request; this effectively ignores the headers
                         in the spec for a single request.
        :type _headers: dict, optional
        :param _host_index: set to override the host_index for a single
                            request; this effectively ignores the host_index
                            in the spec for a single request.
        :type _host_index: int, optional
        :return: Returns the result object.
        """ # noqa: E501

        _param = self._send_message_serialize(
            grant_id=grant_id,
            fields=fields,
            idempotency_key=idempotency_key,
            send_message_request=send_message_request,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "InlineObject",
            '202': "InlineObject",
            '400': "Error2",
            '401': "Error9",
            '403': "Error11",
            '404': "Error10",
            '409': "Error1",
            '429': "Error6",
            '504': "Error1",
        }
        response_data = await self.api_client.call_api(
            *_param,
            _request_timeout=_request_timeout
        )
        await response_data.read()
        return self.api_client.response_deserialize(
            response_data=response_data,
            response_types_map=_response_types_map,
        )


    @validate_call
    async def send_message_without_preload_content(
        self,
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.")],
        fields: Annotated[Optional[StrictStr], Field(description="Include message headers in the send response. Headers are returned in the same `headers` array format as [Get Message](/docs/reference/api/messages/get-messages-id/) responses. If you omit `fields`, Nylas returns the standard send response without a `headers` array.  - `include_headers`: Returns the full set of headers on the response. - `include_basic_headers`: Returns only the three RFC threading headers (`Message-ID`,   `In-Reply-To`, `References`). Use this option when you only need to track message identity   and thread relationships — payload size is significantly smaller than `include_headers`.  Supported on **synchronous** send only. You can't use `fields` with `send_at`: a scheduled send request that includes `fields` returns a `400` error. The parameter has no effect when an Agent Account send is [queued](/docs/v3/agent-accounts/send-limits/#send-queueing) and returns `202`.  For provider support details, see [Using email headers and MIME data](/docs/v3/email/headers-mime-data/#provider-support).")] = None,
        idempotency_key: Annotated[Optional[Annotated[str, Field(strict=True, max_length=256)]], Field(description="A unique, client-generated key (max 256 characters) that lets you safely retry this send request without sending duplicate emails. Nylas caches the response (success or error) for 1 hour, scoped per grant. A retry with the same key and payload returns the cached response with the `Idempotent-Response: true` header set. See [Idempotent send requests](/docs/v3/email/idempotent-send/) for the full retry behavior and error responses.")] = None,
        send_message_request: Optional[SendMessageRequest] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> RESTResponseType:
        """Send a Message

        Sends the specified message. If you want to send the message immediately, omit the `send_at` field from your request. If you want to schedule it to be sent later, set `send_at` to the time you want to send the message, in seconds using the Unix timestamp format.  For more information about scheduling messages, see [Schedule messages to send in the future](/docs/v3/email/scheduled-send/).  To use a custom hostname for link click or message open tracking, provide `tracking_options.domain_name`. Nylas validates that the authenticated organization owns an active certificate for the hostname. If you omit the field, Nylas uses its regional tracking hostname. Scheduled sends validate an explicit custom hostname when you create the schedule and revalidate it immediately before delivery. If the hostname is no longer eligible, the scheduled send fails without falling back to a Nylas hostname.  (Google and Microsoft Graph only) When scheduling a message, you can set `use_draft` to `true` to save the message in the user's Drafts folder until it's sent.  Nylas also supports sending raw MIME messages. For more information, see [Send messages with MIME data](/docs/v3/email/headers-mime-data/#send-messages-with-mime-data).  ### Queued sends on Agent Accounts  When an Agent Account sends faster than its [per-second rate limit](/docs/v3/agent-accounts/send-limits/#per-second-send-rate-limit), Nylas can queue the message instead of rejecting it, and returns `202 Accepted` with the same message object. Queued messages are sent in order, usually within seconds. A message at the back of a full queue can take up to 90 seconds. A queued response never includes the `headers` array, so `fields=include_headers` and `fields=include_basic_headers` have no effect on it. Subscribe to `message.delivered` to confirm that a queued message went out, and to `message.send_failed` to learn if it couldn't be sent. See [Send queueing](/docs/v3/agent-accounts/send-limits/#send-queueing).  ### Limitations  Microsoft Graph and iCloud don't support the `List-Unsubscribe-Post` or `List-Unsubscribe` headers.

        :param grant_id: ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token. (required)
        :type grant_id: str
        :param fields: Include message headers in the send response. Headers are returned in the same `headers` array format as [Get Message](/docs/reference/api/messages/get-messages-id/) responses. If you omit `fields`, Nylas returns the standard send response without a `headers` array.  - `include_headers`: Returns the full set of headers on the response. - `include_basic_headers`: Returns only the three RFC threading headers (`Message-ID`,   `In-Reply-To`, `References`). Use this option when you only need to track message identity   and thread relationships — payload size is significantly smaller than `include_headers`.  Supported on **synchronous** send only. You can't use `fields` with `send_at`: a scheduled send request that includes `fields` returns a `400` error. The parameter has no effect when an Agent Account send is [queued](/docs/v3/agent-accounts/send-limits/#send-queueing) and returns `202`.  For provider support details, see [Using email headers and MIME data](/docs/v3/email/headers-mime-data/#provider-support).
        :type fields: str
        :param idempotency_key: A unique, client-generated key (max 256 characters) that lets you safely retry this send request without sending duplicate emails. Nylas caches the response (success or error) for 1 hour, scoped per grant. A retry with the same key and payload returns the cached response with the `Idempotent-Response: true` header set. See [Idempotent send requests](/docs/v3/email/idempotent-send/) for the full retry behavior and error responses.
        :type idempotency_key: str
        :param send_message_request:
        :type send_message_request: SendMessageRequest
        :param _request_timeout: timeout setting for this request. If one
                                 number provided, it will be total request
                                 timeout. It can also be a pair (tuple) of
                                 (connection, read) timeouts.
        :type _request_timeout: int, tuple(int, int), optional
        :param _request_auth: set to override the auth_settings for an a single
                              request; this effectively ignores the
                              authentication in the spec for a single request.
        :type _request_auth: dict, optional
        :param _content_type: force content-type for the request.
        :type _content_type: str, Optional
        :param _headers: set to override the headers for a single
                         request; this effectively ignores the headers
                         in the spec for a single request.
        :type _headers: dict, optional
        :param _host_index: set to override the host_index for a single
                            request; this effectively ignores the host_index
                            in the spec for a single request.
        :type _host_index: int, optional
        :return: Returns the result object.
        """ # noqa: E501

        _param = self._send_message_serialize(
            grant_id=grant_id,
            fields=fields,
            idempotency_key=idempotency_key,
            send_message_request=send_message_request,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "InlineObject",
            '202': "InlineObject",
            '400': "Error2",
            '401': "Error9",
            '403': "Error11",
            '404': "Error10",
            '409': "Error1",
            '429': "Error6",
            '504': "Error1",
        }
        response_data = await self.api_client.call_api(
            *_param,
            _request_timeout=_request_timeout
        )
        return response_data.response


    @validate_call
    def send_message_sync(
        self,
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.")],
        fields: Annotated[Optional[StrictStr], Field(description="Include message headers in the send response. Headers are returned in the same `headers` array format as [Get Message](/docs/reference/api/messages/get-messages-id/) responses. If you omit `fields`, Nylas returns the standard send response without a `headers` array.  - `include_headers`: Returns the full set of headers on the response. - `include_basic_headers`: Returns only the three RFC threading headers (`Message-ID`,   `In-Reply-To`, `References`). Use this option when you only need to track message identity   and thread relationships — payload size is significantly smaller than `include_headers`.  Supported on **synchronous** send only. You can't use `fields` with `send_at`: a scheduled send request that includes `fields` returns a `400` error. The parameter has no effect when an Agent Account send is [queued](/docs/v3/agent-accounts/send-limits/#send-queueing) and returns `202`.  For provider support details, see [Using email headers and MIME data](/docs/v3/email/headers-mime-data/#provider-support).")] = None,
        idempotency_key: Annotated[Optional[Annotated[str, Field(strict=True, max_length=256)]], Field(description="A unique, client-generated key (max 256 characters) that lets you safely retry this send request without sending duplicate emails. Nylas caches the response (success or error) for 1 hour, scoped per grant. A retry with the same key and payload returns the cached response with the `Idempotent-Response: true` header set. See [Idempotent send requests](/docs/v3/email/idempotent-send/) for the full retry behavior and error responses.")] = None,
        send_message_request: Optional[SendMessageRequest] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> InlineObject:
        """Send a Message (synchronous)

        Synchronous variant of :meth:`send_message`. It calls the asynchronous
        method and blocks until it completes.
        """ # noqa: E501
        return run_sync(
            self.send_message(
                grant_id=grant_id,
                fields=fields,
                idempotency_key=idempotency_key,
                send_message_request=send_message_request,
                _request_timeout=_request_timeout,
                _request_auth=_request_auth,
                _content_type=_content_type,
                _headers=_headers,
                _host_index=_host_index,
            )
        )


    @validate_call
    def send_message_sync_with_http_info(
        self,
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.")],
        fields: Annotated[Optional[StrictStr], Field(description="Include message headers in the send response. Headers are returned in the same `headers` array format as [Get Message](/docs/reference/api/messages/get-messages-id/) responses. If you omit `fields`, Nylas returns the standard send response without a `headers` array.  - `include_headers`: Returns the full set of headers on the response. - `include_basic_headers`: Returns only the three RFC threading headers (`Message-ID`,   `In-Reply-To`, `References`). Use this option when you only need to track message identity   and thread relationships — payload size is significantly smaller than `include_headers`.  Supported on **synchronous** send only. You can't use `fields` with `send_at`: a scheduled send request that includes `fields` returns a `400` error. The parameter has no effect when an Agent Account send is [queued](/docs/v3/agent-accounts/send-limits/#send-queueing) and returns `202`.  For provider support details, see [Using email headers and MIME data](/docs/v3/email/headers-mime-data/#provider-support).")] = None,
        idempotency_key: Annotated[Optional[Annotated[str, Field(strict=True, max_length=256)]], Field(description="A unique, client-generated key (max 256 characters) that lets you safely retry this send request without sending duplicate emails. Nylas caches the response (success or error) for 1 hour, scoped per grant. A retry with the same key and payload returns the cached response with the `Idempotent-Response: true` header set. See [Idempotent send requests](/docs/v3/email/idempotent-send/) for the full retry behavior and error responses.")] = None,
        send_message_request: Optional[SendMessageRequest] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> ApiResponse[InlineObject]:
        """Send a Message (synchronous)

        Synchronous variant of :meth:`send_message_with_http_info`. It calls the
        asynchronous method and blocks until it completes.
        """ # noqa: E501
        return run_sync(
            self.send_message_with_http_info(
                grant_id=grant_id,
                fields=fields,
                idempotency_key=idempotency_key,
                send_message_request=send_message_request,
                _request_timeout=_request_timeout,
                _request_auth=_request_auth,
                _content_type=_content_type,
                _headers=_headers,
                _host_index=_host_index,
            )
        )


    @validate_call
    def send_message_sync_without_preload_content(
        self,
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.")],
        fields: Annotated[Optional[StrictStr], Field(description="Include message headers in the send response. Headers are returned in the same `headers` array format as [Get Message](/docs/reference/api/messages/get-messages-id/) responses. If you omit `fields`, Nylas returns the standard send response without a `headers` array.  - `include_headers`: Returns the full set of headers on the response. - `include_basic_headers`: Returns only the three RFC threading headers (`Message-ID`,   `In-Reply-To`, `References`). Use this option when you only need to track message identity   and thread relationships — payload size is significantly smaller than `include_headers`.  Supported on **synchronous** send only. You can't use `fields` with `send_at`: a scheduled send request that includes `fields` returns a `400` error. The parameter has no effect when an Agent Account send is [queued](/docs/v3/agent-accounts/send-limits/#send-queueing) and returns `202`.  For provider support details, see [Using email headers and MIME data](/docs/v3/email/headers-mime-data/#provider-support).")] = None,
        idempotency_key: Annotated[Optional[Annotated[str, Field(strict=True, max_length=256)]], Field(description="A unique, client-generated key (max 256 characters) that lets you safely retry this send request without sending duplicate emails. Nylas caches the response (success or error) for 1 hour, scoped per grant. A retry with the same key and payload returns the cached response with the `Idempotent-Response: true` header set. See [Idempotent send requests](/docs/v3/email/idempotent-send/) for the full retry behavior and error responses.")] = None,
        send_message_request: Optional[SendMessageRequest] = None,
        _request_timeout: Union[
            None,
            Annotated[StrictFloat, Field(gt=0)],
            Tuple[
                Annotated[StrictFloat, Field(gt=0)],
                Annotated[StrictFloat, Field(gt=0)]
            ]
        ] = None,
        _request_auth: Optional[Dict[StrictStr, Any]] = None,
        _content_type: Optional[StrictStr] = None,
        _headers: Optional[Dict[StrictStr, Any]] = None,
        _host_index: Annotated[StrictInt, Field(ge=0, le=0)] = 0,
    ) -> RESTResponseType:
        """Send a Message (synchronous)

        Synchronous variant of :meth:`send_message_without_preload_content`. It calls
        the asynchronous method and blocks until it completes.
        """ # noqa: E501
        return run_sync(
            self.send_message_without_preload_content(
                grant_id=grant_id,
                fields=fields,
                idempotency_key=idempotency_key,
                send_message_request=send_message_request,
                _request_timeout=_request_timeout,
                _request_auth=_request_auth,
                _content_type=_content_type,
                _headers=_headers,
                _host_index=_host_index,
            )
        )


    def _send_message_serialize(
        self,
        grant_id,
        fields,
        idempotency_key,
        send_message_request,
        _request_auth,
        _content_type,
        _headers,
        _host_index,
    ) -> RequestSerialized:

        _host = None

        _collection_formats: Dict[str, str] = {
        }

        _path_params: Dict[str, str] = {}
        _query_params: List[Tuple[str, str]] = []
        _header_params: Dict[str, Any] = self.api_client._merge_headers(_headers)
        _form_params: List[Tuple[str, str]] = []
        _files: Dict[
            str, Union[str, bytes, List[str], List[bytes], List[Tuple[str, bytes]]]
        ] = {}
        _body_params: Optional[bytes] = None

        # process the path parameters
        if grant_id is not None:
            _path_params['grant_id'] = grant_id
        # process the query parameters
        if fields is not None:
            
            _query_params.append(('fields', fields))
            
        # process the header parameters
        if idempotency_key is not None:
            self.api_client._set_header(_header_params, 'Idempotency-Key', idempotency_key)
        # process the form parameters
        # process the body parameter
        if send_message_request is not None:
            _body_params = send_message_request


        # set the HTTP header `Accept`
        if not any(key.lower() == 'accept' for key in _header_params):
            _header_params['Accept'] = self.api_client.select_header_accept(
                [
                    'application/json'
                ]
            )

        # set the HTTP header `Content-Type`
        if _content_type:
            self.api_client._set_header(_header_params, 'Content-Type', _content_type)
        else:
            _default_content_type = (
                self.api_client.select_header_content_type(
                    [
                        'application/json', 
                        'multipart/form-data'
                    ]
                )
            )
            if _default_content_type is not None:
                self.api_client._set_header(_header_params, 'Content-Type', _default_content_type)

        # authentication setting
        _auth_settings: List[str] = [
            'ACCESS_TOKEN', 
            'NYLAS_API_KEY'
        ]

        return self.api_client.param_serialize(
            method='POST',
            resource_path='/v3/grants/{grant_id}/messages/send',
            path_params=_path_params,
            query_params=_query_params,
            header_params=_header_params,
            body=_body_params,
            post_params=_form_params,
            files=_files,
            auth_settings=_auth_settings,
            collection_formats=_collection_formats,
            _host=_host,
            _request_auth=_request_auth
        )


