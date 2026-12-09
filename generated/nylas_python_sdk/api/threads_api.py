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

from pydantic import Field, StrictBool, StrictInt, StrictStr
from typing import Optional
from typing_extensions import Annotated
from nylas_python_sdk.models.delete_bookings_id200_response import DeleteBookingsId200Response
from nylas_python_sdk.models.inline_object44 import InlineObject44
from nylas_python_sdk.models.inline_object45 import InlineObject45
from nylas_python_sdk.models.update_thread_payload import UpdateThreadPayload

from nylas_python_sdk.api_client import ApiClient, RequestSerialized
from nylas_python_sdk.api_response import ApiResponse
from nylas_python_sdk.rest import RESTResponseType
from nylas_python_sdk.sync_helper import run_sync


class ThreadsApi:
    """NOTE: This class is auto generated by OpenAPI Generator
    Ref: https://openapi-generator.tech

    Do not edit the class manually.
    """

    def __init__(self, api_client=None) -> None:
        if api_client is None:
            api_client = ApiClient.get_default()
        self.api_client = api_client


    @validate_call
    async def delete_threads_id(
        self,
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.")],
        thread_id: Annotated[StrictStr, Field(description="ID of the thread to access. Nylas recommends you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`).")],
        shared_folder_id: Annotated[Optional[StrictStr], Field(description="(Microsoft only) When provided, Nylas returns items from the specified shared folder ID. Required when using `shared_from`. This parameter only accepts a single folder ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information.")] = None,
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
        """Delete a thread

        Moves the specified thread to the Trash, including all messages in the thread.

        :param grant_id: ID of the grant to access. Use `/me/` to refer to the grant associated with an access token. (required)
        :type grant_id: str
        :param thread_id: ID of the thread to access. Nylas recommends you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`). (required)
        :type thread_id: str
        :param shared_folder_id: (Microsoft only) When provided, Nylas returns items from the specified shared folder ID. Required when using `shared_from`. This parameter only accepts a single folder ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information.
        :type shared_folder_id: str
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

        _param = self._delete_threads_id_serialize(
            grant_id=grant_id,
            thread_id=thread_id,
            shared_folder_id=shared_folder_id,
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
    async def delete_threads_id_with_http_info(
        self,
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.")],
        thread_id: Annotated[StrictStr, Field(description="ID of the thread to access. Nylas recommends you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`).")],
        shared_folder_id: Annotated[Optional[StrictStr], Field(description="(Microsoft only) When provided, Nylas returns items from the specified shared folder ID. Required when using `shared_from`. This parameter only accepts a single folder ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information.")] = None,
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
        """Delete a thread

        Moves the specified thread to the Trash, including all messages in the thread.

        :param grant_id: ID of the grant to access. Use `/me/` to refer to the grant associated with an access token. (required)
        :type grant_id: str
        :param thread_id: ID of the thread to access. Nylas recommends you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`). (required)
        :type thread_id: str
        :param shared_folder_id: (Microsoft only) When provided, Nylas returns items from the specified shared folder ID. Required when using `shared_from`. This parameter only accepts a single folder ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information.
        :type shared_folder_id: str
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

        _param = self._delete_threads_id_serialize(
            grant_id=grant_id,
            thread_id=thread_id,
            shared_folder_id=shared_folder_id,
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
    async def delete_threads_id_without_preload_content(
        self,
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.")],
        thread_id: Annotated[StrictStr, Field(description="ID of the thread to access. Nylas recommends you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`).")],
        shared_folder_id: Annotated[Optional[StrictStr], Field(description="(Microsoft only) When provided, Nylas returns items from the specified shared folder ID. Required when using `shared_from`. This parameter only accepts a single folder ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information.")] = None,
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
        """Delete a thread

        Moves the specified thread to the Trash, including all messages in the thread.

        :param grant_id: ID of the grant to access. Use `/me/` to refer to the grant associated with an access token. (required)
        :type grant_id: str
        :param thread_id: ID of the thread to access. Nylas recommends you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`). (required)
        :type thread_id: str
        :param shared_folder_id: (Microsoft only) When provided, Nylas returns items from the specified shared folder ID. Required when using `shared_from`. This parameter only accepts a single folder ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information.
        :type shared_folder_id: str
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

        _param = self._delete_threads_id_serialize(
            grant_id=grant_id,
            thread_id=thread_id,
            shared_folder_id=shared_folder_id,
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
    def delete_threads_id_sync(
        self,
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.")],
        thread_id: Annotated[StrictStr, Field(description="ID of the thread to access. Nylas recommends you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`).")],
        shared_folder_id: Annotated[Optional[StrictStr], Field(description="(Microsoft only) When provided, Nylas returns items from the specified shared folder ID. Required when using `shared_from`. This parameter only accepts a single folder ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information.")] = None,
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
        """Delete a thread (synchronous)

        Synchronous variant of :meth:`delete_threads_id`. It calls the asynchronous
        method and blocks until it completes.
        """ # noqa: E501
        return run_sync(
            self.delete_threads_id(
                grant_id=grant_id,
                thread_id=thread_id,
                shared_folder_id=shared_folder_id,
                shared_from=shared_from,
                _request_timeout=_request_timeout,
                _request_auth=_request_auth,
                _content_type=_content_type,
                _headers=_headers,
                _host_index=_host_index,
            )
        )


    @validate_call
    def delete_threads_id_sync_with_http_info(
        self,
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.")],
        thread_id: Annotated[StrictStr, Field(description="ID of the thread to access. Nylas recommends you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`).")],
        shared_folder_id: Annotated[Optional[StrictStr], Field(description="(Microsoft only) When provided, Nylas returns items from the specified shared folder ID. Required when using `shared_from`. This parameter only accepts a single folder ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information.")] = None,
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
        """Delete a thread (synchronous)

        Synchronous variant of :meth:`delete_threads_id_with_http_info`. It calls the
        asynchronous method and blocks until it completes.
        """ # noqa: E501
        return run_sync(
            self.delete_threads_id_with_http_info(
                grant_id=grant_id,
                thread_id=thread_id,
                shared_folder_id=shared_folder_id,
                shared_from=shared_from,
                _request_timeout=_request_timeout,
                _request_auth=_request_auth,
                _content_type=_content_type,
                _headers=_headers,
                _host_index=_host_index,
            )
        )


    @validate_call
    def delete_threads_id_sync_without_preload_content(
        self,
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.")],
        thread_id: Annotated[StrictStr, Field(description="ID of the thread to access. Nylas recommends you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`).")],
        shared_folder_id: Annotated[Optional[StrictStr], Field(description="(Microsoft only) When provided, Nylas returns items from the specified shared folder ID. Required when using `shared_from`. This parameter only accepts a single folder ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information.")] = None,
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
        """Delete a thread (synchronous)

        Synchronous variant of :meth:`delete_threads_id_without_preload_content`. It calls
        the asynchronous method and blocks until it completes.
        """ # noqa: E501
        return run_sync(
            self.delete_threads_id_without_preload_content(
                grant_id=grant_id,
                thread_id=thread_id,
                shared_folder_id=shared_folder_id,
                shared_from=shared_from,
                _request_timeout=_request_timeout,
                _request_auth=_request_auth,
                _content_type=_content_type,
                _headers=_headers,
                _host_index=_host_index,
            )
        )


    def _delete_threads_id_serialize(
        self,
        grant_id,
        thread_id,
        shared_folder_id,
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
        if thread_id is not None:
            _path_params['thread_id'] = thread_id
        # process the query parameters
        if shared_folder_id is not None:
            
            _query_params.append(('shared_folder_id', shared_folder_id))
            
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
            resource_path='/v3/grants/{grant_id}/threads/{thread_id}',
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
    async def get_threads(
        self,
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.")],
        any_email: Annotated[Optional[StrictStr], Field(description="Filter for threads that contain messages sent to or received from the email addresses in the comma-separated list. You may specify a maximum of 25 email addresses per query.")] = None,
        bcc: Annotated[Optional[StrictStr], Field(description="Filter for threads that contain messages BCC'd to the specified email address. Because most SMTP gateways remove BCC information from sent messages, any messages that Nylas returns are likely sent from the parent account.  For Microsoft grants, Nylas sometimes doesn't return messages that satisfy the conditions of this query parameter. This is because of a limitation on the provider. Instead, you can use the `thread_id` to retrieve a specific conversation.")] = None,
        cc: Annotated[Optional[StrictStr], Field(description="Filter for threads that contain messages CC'd to the specified email address.  For Microsoft grants, Nylas sometimes doesn't return messages that satisfy the conditions of this query parameter. This is because of a limitation on the provider. Instead, you can use the `thread_id` to retrieve a specific conversation.")] = None,
        var_from: Annotated[Optional[StrictStr], Field(description="Filter for threads that include messages sent from the specified email address. If you want to filter for threads that include messages sent from the current grant, use the `in` query parameter and specify the Sent folder instead.  For Microsoft grants, Nylas sometimes doesn't return messages that satisfy the conditions of this query parameter. This is because of a limitation on the provider. Instead, you can use the `thread_id` to retrieve a specific conversation.")] = None,
        has_attachment: Annotated[Optional[StrictBool], Field(description="When `true`, filters for threads that include attachments.")] = None,
        var_in: Annotated[Optional[StrictStr], Field(description="Return messages in the specified folder or label, by folder ID. Required when using `shared_from`.")] = None,
        earliest_message_date: Annotated[Optional[StrictInt], Field(description="(Agent Accounts only) Filter for threads whose earliest message was sent or received at or after the specified time, in Unix timestamp format. Other providers return a `400` error.")] = None,
        latest_message_after: Annotated[Optional[StrictInt], Field(description="Filter for threads whose most recent message was received after the specified time, in Unix timestamp format.")] = None,
        latest_message_before: Annotated[Optional[StrictInt], Field(description="Filter for threads whose most recent message was received before the specified time, in Unix timestamp format.")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=50, strict=True)]], Field(description="The maximum number of objects to return. See [pagination](/docs/reference/api/#pagination) for more information.")] = None,
        page_token: Annotated[Optional[StrictStr], Field(description="An identifier that specifies which page of data to return. You can get this value from the `next_cursor` response field. See [Pagination](/docs/reference/api/#pagination) for more information.")] = None,
        search_query_native: Annotated[Optional[StrictStr], Field(description="Specify a URL-encoded search query. Connected providers use their provider-specific syntax, while Nylas Agent Accounts use Nylas full-text search syntax. The query parameters that you can use alongside `search_query_native` depend on the provider:  - **Google**: `in`, `limit`, and `page_token` - **Microsoft**: `in`, `limit`, and `page_token` - **IMAP/Yahoo/iCloud**: Any parameter - **EWS**: Any parameter _except_ `thread_id` - **Nylas Agent Accounts**: Any other parameter supported for Agent Accounts by this endpoint  For an overview of searching messages and threads with `search_query_native` across providers, see [Searching with Nylas](/docs/dev-guide/best-practices/search/#search-messages-and-threads-using-search_query_native). If you're using a Nylas Agent Account, see [Email search for Agent Accounts](/docs/v3/agent-accounts/email-search/) for the complete Nylas search syntax, examples, and limits.")] = None,
        select: Annotated[Optional[StrictStr], Field(description="Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.")] = None,
        shared_from: Annotated[Optional[StrictStr], Field(description="(Microsoft only) When provided, Nylas returns items that were shared from the specified email address. It also accepts grant ID. This parameter only accepts single email address or grant ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information.")] = None,
        starred: Annotated[Optional[StrictBool], Field(description="Filter for threads that contain one or more starred messages.")] = None,
        subject: Annotated[Optional[StrictStr], Field(description="Return threads that contain messages with a matching subject. This filter is case-sensitive and returns partial matches.")] = None,
        to: Annotated[Optional[StrictStr], Field(description="Filter for threads that contain messages sent to the specified email address.  For Microsoft grants, Nylas sometimes doesn't return messages that satisfy the conditions of this query parameter. This is because of a limitation on the provider. Instead, you can use the `thread_id` to retrieve a specific conversation.")] = None,
        unread: Annotated[Optional[StrictBool], Field(description="Filter for threads that contain one or more unread messages.")] = None,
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
    ) -> InlineObject44:
        """Return all threads

        Returns all threads.  For Microsoft, IMAP, iCloud, Yahoo, and EWS, threads are ordered reverse chronologically by the latest message received.  For Google, thread ordering is not guaranteed to be reverse chronological due to a Gmail API limitation. However, setting the `in` query parameter improves the likelihood of reverse chronological ordering significantly (approximately 40%). While reverse chronological ordering remains unguaranteed even with the `in` parameter, we recommend using it to increase the chance of this ordering pattern.  <div id=\"admonition-warning\"> ⚠️ <b>Your users might receive a large number of threaded messages</b>. If you encounter <a href=\"/docs/api/errors/400-response/\"><code>429</code> errors</a> or provider <a href=\"/docs/dev-guide/platform/rate-limits/\">rate limits</a> when listing all threads, Nylas recommends you set the <code>limit</code> parameter to 20 and add <a href=\"#query-parameters\">query parameters</a> to your request to limit the results.</div>

        :param grant_id: ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token. (required)
        :type grant_id: str
        :param any_email: Filter for threads that contain messages sent to or received from the email addresses in the comma-separated list. You may specify a maximum of 25 email addresses per query.
        :type any_email: str
        :param bcc: Filter for threads that contain messages BCC'd to the specified email address. Because most SMTP gateways remove BCC information from sent messages, any messages that Nylas returns are likely sent from the parent account.  For Microsoft grants, Nylas sometimes doesn't return messages that satisfy the conditions of this query parameter. This is because of a limitation on the provider. Instead, you can use the `thread_id` to retrieve a specific conversation.
        :type bcc: str
        :param cc: Filter for threads that contain messages CC'd to the specified email address.  For Microsoft grants, Nylas sometimes doesn't return messages that satisfy the conditions of this query parameter. This is because of a limitation on the provider. Instead, you can use the `thread_id` to retrieve a specific conversation.
        :type cc: str
        :param var_from: Filter for threads that include messages sent from the specified email address. If you want to filter for threads that include messages sent from the current grant, use the `in` query parameter and specify the Sent folder instead.  For Microsoft grants, Nylas sometimes doesn't return messages that satisfy the conditions of this query parameter. This is because of a limitation on the provider. Instead, you can use the `thread_id` to retrieve a specific conversation.
        :type var_from: str
        :param has_attachment: When `true`, filters for threads that include attachments.
        :type has_attachment: bool
        :param var_in: Return messages in the specified folder or label, by folder ID. Required when using `shared_from`.
        :type var_in: str
        :param earliest_message_date: (Agent Accounts only) Filter for threads whose earliest message was sent or received at or after the specified time, in Unix timestamp format. Other providers return a `400` error.
        :type earliest_message_date: int
        :param latest_message_after: Filter for threads whose most recent message was received after the specified time, in Unix timestamp format.
        :type latest_message_after: int
        :param latest_message_before: Filter for threads whose most recent message was received before the specified time, in Unix timestamp format.
        :type latest_message_before: int
        :param limit: The maximum number of objects to return. See [pagination](/docs/reference/api/#pagination) for more information.
        :type limit: int
        :param page_token: An identifier that specifies which page of data to return. You can get this value from the `next_cursor` response field. See [Pagination](/docs/reference/api/#pagination) for more information.
        :type page_token: str
        :param search_query_native: Specify a URL-encoded search query. Connected providers use their provider-specific syntax, while Nylas Agent Accounts use Nylas full-text search syntax. The query parameters that you can use alongside `search_query_native` depend on the provider:  - **Google**: `in`, `limit`, and `page_token` - **Microsoft**: `in`, `limit`, and `page_token` - **IMAP/Yahoo/iCloud**: Any parameter - **EWS**: Any parameter _except_ `thread_id` - **Nylas Agent Accounts**: Any other parameter supported for Agent Accounts by this endpoint  For an overview of searching messages and threads with `search_query_native` across providers, see [Searching with Nylas](/docs/dev-guide/best-practices/search/#search-messages-and-threads-using-search_query_native). If you're using a Nylas Agent Account, see [Email search for Agent Accounts](/docs/v3/agent-accounts/email-search/) for the complete Nylas search syntax, examples, and limits.
        :type search_query_native: str
        :param select: Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.
        :type select: str
        :param shared_from: (Microsoft only) When provided, Nylas returns items that were shared from the specified email address. It also accepts grant ID. This parameter only accepts single email address or grant ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information.
        :type shared_from: str
        :param starred: Filter for threads that contain one or more starred messages.
        :type starred: bool
        :param subject: Return threads that contain messages with a matching subject. This filter is case-sensitive and returns partial matches.
        :type subject: str
        :param to: Filter for threads that contain messages sent to the specified email address.  For Microsoft grants, Nylas sometimes doesn't return messages that satisfy the conditions of this query parameter. This is because of a limitation on the provider. Instead, you can use the `thread_id` to retrieve a specific conversation.
        :type to: str
        :param unread: Filter for threads that contain one or more unread messages.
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

        _param = self._get_threads_serialize(
            grant_id=grant_id,
            any_email=any_email,
            bcc=bcc,
            cc=cc,
            var_from=var_from,
            has_attachment=has_attachment,
            var_in=var_in,
            earliest_message_date=earliest_message_date,
            latest_message_after=latest_message_after,
            latest_message_before=latest_message_before,
            limit=limit,
            page_token=page_token,
            search_query_native=search_query_native,
            select=select,
            shared_from=shared_from,
            starred=starred,
            subject=subject,
            to=to,
            unread=unread,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "InlineObject44",
            '400': "Error2",
            '401': "Error9",
            '403': "Error11",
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
    async def get_threads_with_http_info(
        self,
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.")],
        any_email: Annotated[Optional[StrictStr], Field(description="Filter for threads that contain messages sent to or received from the email addresses in the comma-separated list. You may specify a maximum of 25 email addresses per query.")] = None,
        bcc: Annotated[Optional[StrictStr], Field(description="Filter for threads that contain messages BCC'd to the specified email address. Because most SMTP gateways remove BCC information from sent messages, any messages that Nylas returns are likely sent from the parent account.  For Microsoft grants, Nylas sometimes doesn't return messages that satisfy the conditions of this query parameter. This is because of a limitation on the provider. Instead, you can use the `thread_id` to retrieve a specific conversation.")] = None,
        cc: Annotated[Optional[StrictStr], Field(description="Filter for threads that contain messages CC'd to the specified email address.  For Microsoft grants, Nylas sometimes doesn't return messages that satisfy the conditions of this query parameter. This is because of a limitation on the provider. Instead, you can use the `thread_id` to retrieve a specific conversation.")] = None,
        var_from: Annotated[Optional[StrictStr], Field(description="Filter for threads that include messages sent from the specified email address. If you want to filter for threads that include messages sent from the current grant, use the `in` query parameter and specify the Sent folder instead.  For Microsoft grants, Nylas sometimes doesn't return messages that satisfy the conditions of this query parameter. This is because of a limitation on the provider. Instead, you can use the `thread_id` to retrieve a specific conversation.")] = None,
        has_attachment: Annotated[Optional[StrictBool], Field(description="When `true`, filters for threads that include attachments.")] = None,
        var_in: Annotated[Optional[StrictStr], Field(description="Return messages in the specified folder or label, by folder ID. Required when using `shared_from`.")] = None,
        earliest_message_date: Annotated[Optional[StrictInt], Field(description="(Agent Accounts only) Filter for threads whose earliest message was sent or received at or after the specified time, in Unix timestamp format. Other providers return a `400` error.")] = None,
        latest_message_after: Annotated[Optional[StrictInt], Field(description="Filter for threads whose most recent message was received after the specified time, in Unix timestamp format.")] = None,
        latest_message_before: Annotated[Optional[StrictInt], Field(description="Filter for threads whose most recent message was received before the specified time, in Unix timestamp format.")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=50, strict=True)]], Field(description="The maximum number of objects to return. See [pagination](/docs/reference/api/#pagination) for more information.")] = None,
        page_token: Annotated[Optional[StrictStr], Field(description="An identifier that specifies which page of data to return. You can get this value from the `next_cursor` response field. See [Pagination](/docs/reference/api/#pagination) for more information.")] = None,
        search_query_native: Annotated[Optional[StrictStr], Field(description="Specify a URL-encoded search query. Connected providers use their provider-specific syntax, while Nylas Agent Accounts use Nylas full-text search syntax. The query parameters that you can use alongside `search_query_native` depend on the provider:  - **Google**: `in`, `limit`, and `page_token` - **Microsoft**: `in`, `limit`, and `page_token` - **IMAP/Yahoo/iCloud**: Any parameter - **EWS**: Any parameter _except_ `thread_id` - **Nylas Agent Accounts**: Any other parameter supported for Agent Accounts by this endpoint  For an overview of searching messages and threads with `search_query_native` across providers, see [Searching with Nylas](/docs/dev-guide/best-practices/search/#search-messages-and-threads-using-search_query_native). If you're using a Nylas Agent Account, see [Email search for Agent Accounts](/docs/v3/agent-accounts/email-search/) for the complete Nylas search syntax, examples, and limits.")] = None,
        select: Annotated[Optional[StrictStr], Field(description="Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.")] = None,
        shared_from: Annotated[Optional[StrictStr], Field(description="(Microsoft only) When provided, Nylas returns items that were shared from the specified email address. It also accepts grant ID. This parameter only accepts single email address or grant ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information.")] = None,
        starred: Annotated[Optional[StrictBool], Field(description="Filter for threads that contain one or more starred messages.")] = None,
        subject: Annotated[Optional[StrictStr], Field(description="Return threads that contain messages with a matching subject. This filter is case-sensitive and returns partial matches.")] = None,
        to: Annotated[Optional[StrictStr], Field(description="Filter for threads that contain messages sent to the specified email address.  For Microsoft grants, Nylas sometimes doesn't return messages that satisfy the conditions of this query parameter. This is because of a limitation on the provider. Instead, you can use the `thread_id` to retrieve a specific conversation.")] = None,
        unread: Annotated[Optional[StrictBool], Field(description="Filter for threads that contain one or more unread messages.")] = None,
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
    ) -> ApiResponse[InlineObject44]:
        """Return all threads

        Returns all threads.  For Microsoft, IMAP, iCloud, Yahoo, and EWS, threads are ordered reverse chronologically by the latest message received.  For Google, thread ordering is not guaranteed to be reverse chronological due to a Gmail API limitation. However, setting the `in` query parameter improves the likelihood of reverse chronological ordering significantly (approximately 40%). While reverse chronological ordering remains unguaranteed even with the `in` parameter, we recommend using it to increase the chance of this ordering pattern.  <div id=\"admonition-warning\"> ⚠️ <b>Your users might receive a large number of threaded messages</b>. If you encounter <a href=\"/docs/api/errors/400-response/\"><code>429</code> errors</a> or provider <a href=\"/docs/dev-guide/platform/rate-limits/\">rate limits</a> when listing all threads, Nylas recommends you set the <code>limit</code> parameter to 20 and add <a href=\"#query-parameters\">query parameters</a> to your request to limit the results.</div>

        :param grant_id: ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token. (required)
        :type grant_id: str
        :param any_email: Filter for threads that contain messages sent to or received from the email addresses in the comma-separated list. You may specify a maximum of 25 email addresses per query.
        :type any_email: str
        :param bcc: Filter for threads that contain messages BCC'd to the specified email address. Because most SMTP gateways remove BCC information from sent messages, any messages that Nylas returns are likely sent from the parent account.  For Microsoft grants, Nylas sometimes doesn't return messages that satisfy the conditions of this query parameter. This is because of a limitation on the provider. Instead, you can use the `thread_id` to retrieve a specific conversation.
        :type bcc: str
        :param cc: Filter for threads that contain messages CC'd to the specified email address.  For Microsoft grants, Nylas sometimes doesn't return messages that satisfy the conditions of this query parameter. This is because of a limitation on the provider. Instead, you can use the `thread_id` to retrieve a specific conversation.
        :type cc: str
        :param var_from: Filter for threads that include messages sent from the specified email address. If you want to filter for threads that include messages sent from the current grant, use the `in` query parameter and specify the Sent folder instead.  For Microsoft grants, Nylas sometimes doesn't return messages that satisfy the conditions of this query parameter. This is because of a limitation on the provider. Instead, you can use the `thread_id` to retrieve a specific conversation.
        :type var_from: str
        :param has_attachment: When `true`, filters for threads that include attachments.
        :type has_attachment: bool
        :param var_in: Return messages in the specified folder or label, by folder ID. Required when using `shared_from`.
        :type var_in: str
        :param earliest_message_date: (Agent Accounts only) Filter for threads whose earliest message was sent or received at or after the specified time, in Unix timestamp format. Other providers return a `400` error.
        :type earliest_message_date: int
        :param latest_message_after: Filter for threads whose most recent message was received after the specified time, in Unix timestamp format.
        :type latest_message_after: int
        :param latest_message_before: Filter for threads whose most recent message was received before the specified time, in Unix timestamp format.
        :type latest_message_before: int
        :param limit: The maximum number of objects to return. See [pagination](/docs/reference/api/#pagination) for more information.
        :type limit: int
        :param page_token: An identifier that specifies which page of data to return. You can get this value from the `next_cursor` response field. See [Pagination](/docs/reference/api/#pagination) for more information.
        :type page_token: str
        :param search_query_native: Specify a URL-encoded search query. Connected providers use their provider-specific syntax, while Nylas Agent Accounts use Nylas full-text search syntax. The query parameters that you can use alongside `search_query_native` depend on the provider:  - **Google**: `in`, `limit`, and `page_token` - **Microsoft**: `in`, `limit`, and `page_token` - **IMAP/Yahoo/iCloud**: Any parameter - **EWS**: Any parameter _except_ `thread_id` - **Nylas Agent Accounts**: Any other parameter supported for Agent Accounts by this endpoint  For an overview of searching messages and threads with `search_query_native` across providers, see [Searching with Nylas](/docs/dev-guide/best-practices/search/#search-messages-and-threads-using-search_query_native). If you're using a Nylas Agent Account, see [Email search for Agent Accounts](/docs/v3/agent-accounts/email-search/) for the complete Nylas search syntax, examples, and limits.
        :type search_query_native: str
        :param select: Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.
        :type select: str
        :param shared_from: (Microsoft only) When provided, Nylas returns items that were shared from the specified email address. It also accepts grant ID. This parameter only accepts single email address or grant ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information.
        :type shared_from: str
        :param starred: Filter for threads that contain one or more starred messages.
        :type starred: bool
        :param subject: Return threads that contain messages with a matching subject. This filter is case-sensitive and returns partial matches.
        :type subject: str
        :param to: Filter for threads that contain messages sent to the specified email address.  For Microsoft grants, Nylas sometimes doesn't return messages that satisfy the conditions of this query parameter. This is because of a limitation on the provider. Instead, you can use the `thread_id` to retrieve a specific conversation.
        :type to: str
        :param unread: Filter for threads that contain one or more unread messages.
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

        _param = self._get_threads_serialize(
            grant_id=grant_id,
            any_email=any_email,
            bcc=bcc,
            cc=cc,
            var_from=var_from,
            has_attachment=has_attachment,
            var_in=var_in,
            earliest_message_date=earliest_message_date,
            latest_message_after=latest_message_after,
            latest_message_before=latest_message_before,
            limit=limit,
            page_token=page_token,
            search_query_native=search_query_native,
            select=select,
            shared_from=shared_from,
            starred=starred,
            subject=subject,
            to=to,
            unread=unread,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "InlineObject44",
            '400': "Error2",
            '401': "Error9",
            '403': "Error11",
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
    async def get_threads_without_preload_content(
        self,
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.")],
        any_email: Annotated[Optional[StrictStr], Field(description="Filter for threads that contain messages sent to or received from the email addresses in the comma-separated list. You may specify a maximum of 25 email addresses per query.")] = None,
        bcc: Annotated[Optional[StrictStr], Field(description="Filter for threads that contain messages BCC'd to the specified email address. Because most SMTP gateways remove BCC information from sent messages, any messages that Nylas returns are likely sent from the parent account.  For Microsoft grants, Nylas sometimes doesn't return messages that satisfy the conditions of this query parameter. This is because of a limitation on the provider. Instead, you can use the `thread_id` to retrieve a specific conversation.")] = None,
        cc: Annotated[Optional[StrictStr], Field(description="Filter for threads that contain messages CC'd to the specified email address.  For Microsoft grants, Nylas sometimes doesn't return messages that satisfy the conditions of this query parameter. This is because of a limitation on the provider. Instead, you can use the `thread_id` to retrieve a specific conversation.")] = None,
        var_from: Annotated[Optional[StrictStr], Field(description="Filter for threads that include messages sent from the specified email address. If you want to filter for threads that include messages sent from the current grant, use the `in` query parameter and specify the Sent folder instead.  For Microsoft grants, Nylas sometimes doesn't return messages that satisfy the conditions of this query parameter. This is because of a limitation on the provider. Instead, you can use the `thread_id` to retrieve a specific conversation.")] = None,
        has_attachment: Annotated[Optional[StrictBool], Field(description="When `true`, filters for threads that include attachments.")] = None,
        var_in: Annotated[Optional[StrictStr], Field(description="Return messages in the specified folder or label, by folder ID. Required when using `shared_from`.")] = None,
        earliest_message_date: Annotated[Optional[StrictInt], Field(description="(Agent Accounts only) Filter for threads whose earliest message was sent or received at or after the specified time, in Unix timestamp format. Other providers return a `400` error.")] = None,
        latest_message_after: Annotated[Optional[StrictInt], Field(description="Filter for threads whose most recent message was received after the specified time, in Unix timestamp format.")] = None,
        latest_message_before: Annotated[Optional[StrictInt], Field(description="Filter for threads whose most recent message was received before the specified time, in Unix timestamp format.")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=50, strict=True)]], Field(description="The maximum number of objects to return. See [pagination](/docs/reference/api/#pagination) for more information.")] = None,
        page_token: Annotated[Optional[StrictStr], Field(description="An identifier that specifies which page of data to return. You can get this value from the `next_cursor` response field. See [Pagination](/docs/reference/api/#pagination) for more information.")] = None,
        search_query_native: Annotated[Optional[StrictStr], Field(description="Specify a URL-encoded search query. Connected providers use their provider-specific syntax, while Nylas Agent Accounts use Nylas full-text search syntax. The query parameters that you can use alongside `search_query_native` depend on the provider:  - **Google**: `in`, `limit`, and `page_token` - **Microsoft**: `in`, `limit`, and `page_token` - **IMAP/Yahoo/iCloud**: Any parameter - **EWS**: Any parameter _except_ `thread_id` - **Nylas Agent Accounts**: Any other parameter supported for Agent Accounts by this endpoint  For an overview of searching messages and threads with `search_query_native` across providers, see [Searching with Nylas](/docs/dev-guide/best-practices/search/#search-messages-and-threads-using-search_query_native). If you're using a Nylas Agent Account, see [Email search for Agent Accounts](/docs/v3/agent-accounts/email-search/) for the complete Nylas search syntax, examples, and limits.")] = None,
        select: Annotated[Optional[StrictStr], Field(description="Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.")] = None,
        shared_from: Annotated[Optional[StrictStr], Field(description="(Microsoft only) When provided, Nylas returns items that were shared from the specified email address. It also accepts grant ID. This parameter only accepts single email address or grant ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information.")] = None,
        starred: Annotated[Optional[StrictBool], Field(description="Filter for threads that contain one or more starred messages.")] = None,
        subject: Annotated[Optional[StrictStr], Field(description="Return threads that contain messages with a matching subject. This filter is case-sensitive and returns partial matches.")] = None,
        to: Annotated[Optional[StrictStr], Field(description="Filter for threads that contain messages sent to the specified email address.  For Microsoft grants, Nylas sometimes doesn't return messages that satisfy the conditions of this query parameter. This is because of a limitation on the provider. Instead, you can use the `thread_id` to retrieve a specific conversation.")] = None,
        unread: Annotated[Optional[StrictBool], Field(description="Filter for threads that contain one or more unread messages.")] = None,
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
        """Return all threads

        Returns all threads.  For Microsoft, IMAP, iCloud, Yahoo, and EWS, threads are ordered reverse chronologically by the latest message received.  For Google, thread ordering is not guaranteed to be reverse chronological due to a Gmail API limitation. However, setting the `in` query parameter improves the likelihood of reverse chronological ordering significantly (approximately 40%). While reverse chronological ordering remains unguaranteed even with the `in` parameter, we recommend using it to increase the chance of this ordering pattern.  <div id=\"admonition-warning\"> ⚠️ <b>Your users might receive a large number of threaded messages</b>. If you encounter <a href=\"/docs/api/errors/400-response/\"><code>429</code> errors</a> or provider <a href=\"/docs/dev-guide/platform/rate-limits/\">rate limits</a> when listing all threads, Nylas recommends you set the <code>limit</code> parameter to 20 and add <a href=\"#query-parameters\">query parameters</a> to your request to limit the results.</div>

        :param grant_id: ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token. (required)
        :type grant_id: str
        :param any_email: Filter for threads that contain messages sent to or received from the email addresses in the comma-separated list. You may specify a maximum of 25 email addresses per query.
        :type any_email: str
        :param bcc: Filter for threads that contain messages BCC'd to the specified email address. Because most SMTP gateways remove BCC information from sent messages, any messages that Nylas returns are likely sent from the parent account.  For Microsoft grants, Nylas sometimes doesn't return messages that satisfy the conditions of this query parameter. This is because of a limitation on the provider. Instead, you can use the `thread_id` to retrieve a specific conversation.
        :type bcc: str
        :param cc: Filter for threads that contain messages CC'd to the specified email address.  For Microsoft grants, Nylas sometimes doesn't return messages that satisfy the conditions of this query parameter. This is because of a limitation on the provider. Instead, you can use the `thread_id` to retrieve a specific conversation.
        :type cc: str
        :param var_from: Filter for threads that include messages sent from the specified email address. If you want to filter for threads that include messages sent from the current grant, use the `in` query parameter and specify the Sent folder instead.  For Microsoft grants, Nylas sometimes doesn't return messages that satisfy the conditions of this query parameter. This is because of a limitation on the provider. Instead, you can use the `thread_id` to retrieve a specific conversation.
        :type var_from: str
        :param has_attachment: When `true`, filters for threads that include attachments.
        :type has_attachment: bool
        :param var_in: Return messages in the specified folder or label, by folder ID. Required when using `shared_from`.
        :type var_in: str
        :param earliest_message_date: (Agent Accounts only) Filter for threads whose earliest message was sent or received at or after the specified time, in Unix timestamp format. Other providers return a `400` error.
        :type earliest_message_date: int
        :param latest_message_after: Filter for threads whose most recent message was received after the specified time, in Unix timestamp format.
        :type latest_message_after: int
        :param latest_message_before: Filter for threads whose most recent message was received before the specified time, in Unix timestamp format.
        :type latest_message_before: int
        :param limit: The maximum number of objects to return. See [pagination](/docs/reference/api/#pagination) for more information.
        :type limit: int
        :param page_token: An identifier that specifies which page of data to return. You can get this value from the `next_cursor` response field. See [Pagination](/docs/reference/api/#pagination) for more information.
        :type page_token: str
        :param search_query_native: Specify a URL-encoded search query. Connected providers use their provider-specific syntax, while Nylas Agent Accounts use Nylas full-text search syntax. The query parameters that you can use alongside `search_query_native` depend on the provider:  - **Google**: `in`, `limit`, and `page_token` - **Microsoft**: `in`, `limit`, and `page_token` - **IMAP/Yahoo/iCloud**: Any parameter - **EWS**: Any parameter _except_ `thread_id` - **Nylas Agent Accounts**: Any other parameter supported for Agent Accounts by this endpoint  For an overview of searching messages and threads with `search_query_native` across providers, see [Searching with Nylas](/docs/dev-guide/best-practices/search/#search-messages-and-threads-using-search_query_native). If you're using a Nylas Agent Account, see [Email search for Agent Accounts](/docs/v3/agent-accounts/email-search/) for the complete Nylas search syntax, examples, and limits.
        :type search_query_native: str
        :param select: Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.
        :type select: str
        :param shared_from: (Microsoft only) When provided, Nylas returns items that were shared from the specified email address. It also accepts grant ID. This parameter only accepts single email address or grant ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information.
        :type shared_from: str
        :param starred: Filter for threads that contain one or more starred messages.
        :type starred: bool
        :param subject: Return threads that contain messages with a matching subject. This filter is case-sensitive and returns partial matches.
        :type subject: str
        :param to: Filter for threads that contain messages sent to the specified email address.  For Microsoft grants, Nylas sometimes doesn't return messages that satisfy the conditions of this query parameter. This is because of a limitation on the provider. Instead, you can use the `thread_id` to retrieve a specific conversation.
        :type to: str
        :param unread: Filter for threads that contain one or more unread messages.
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

        _param = self._get_threads_serialize(
            grant_id=grant_id,
            any_email=any_email,
            bcc=bcc,
            cc=cc,
            var_from=var_from,
            has_attachment=has_attachment,
            var_in=var_in,
            earliest_message_date=earliest_message_date,
            latest_message_after=latest_message_after,
            latest_message_before=latest_message_before,
            limit=limit,
            page_token=page_token,
            search_query_native=search_query_native,
            select=select,
            shared_from=shared_from,
            starred=starred,
            subject=subject,
            to=to,
            unread=unread,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "InlineObject44",
            '400': "Error2",
            '401': "Error9",
            '403': "Error11",
            '429': "Error6",
            '504': "Error1",
        }
        response_data = await self.api_client.call_api(
            *_param,
            _request_timeout=_request_timeout
        )
        return response_data.response


    @validate_call
    def get_threads_sync(
        self,
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.")],
        any_email: Annotated[Optional[StrictStr], Field(description="Filter for threads that contain messages sent to or received from the email addresses in the comma-separated list. You may specify a maximum of 25 email addresses per query.")] = None,
        bcc: Annotated[Optional[StrictStr], Field(description="Filter for threads that contain messages BCC'd to the specified email address. Because most SMTP gateways remove BCC information from sent messages, any messages that Nylas returns are likely sent from the parent account.  For Microsoft grants, Nylas sometimes doesn't return messages that satisfy the conditions of this query parameter. This is because of a limitation on the provider. Instead, you can use the `thread_id` to retrieve a specific conversation.")] = None,
        cc: Annotated[Optional[StrictStr], Field(description="Filter for threads that contain messages CC'd to the specified email address.  For Microsoft grants, Nylas sometimes doesn't return messages that satisfy the conditions of this query parameter. This is because of a limitation on the provider. Instead, you can use the `thread_id` to retrieve a specific conversation.")] = None,
        var_from: Annotated[Optional[StrictStr], Field(description="Filter for threads that include messages sent from the specified email address. If you want to filter for threads that include messages sent from the current grant, use the `in` query parameter and specify the Sent folder instead.  For Microsoft grants, Nylas sometimes doesn't return messages that satisfy the conditions of this query parameter. This is because of a limitation on the provider. Instead, you can use the `thread_id` to retrieve a specific conversation.")] = None,
        has_attachment: Annotated[Optional[StrictBool], Field(description="When `true`, filters for threads that include attachments.")] = None,
        var_in: Annotated[Optional[StrictStr], Field(description="Return messages in the specified folder or label, by folder ID. Required when using `shared_from`.")] = None,
        earliest_message_date: Annotated[Optional[StrictInt], Field(description="(Agent Accounts only) Filter for threads whose earliest message was sent or received at or after the specified time, in Unix timestamp format. Other providers return a `400` error.")] = None,
        latest_message_after: Annotated[Optional[StrictInt], Field(description="Filter for threads whose most recent message was received after the specified time, in Unix timestamp format.")] = None,
        latest_message_before: Annotated[Optional[StrictInt], Field(description="Filter for threads whose most recent message was received before the specified time, in Unix timestamp format.")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=50, strict=True)]], Field(description="The maximum number of objects to return. See [pagination](/docs/reference/api/#pagination) for more information.")] = None,
        page_token: Annotated[Optional[StrictStr], Field(description="An identifier that specifies which page of data to return. You can get this value from the `next_cursor` response field. See [Pagination](/docs/reference/api/#pagination) for more information.")] = None,
        search_query_native: Annotated[Optional[StrictStr], Field(description="Specify a URL-encoded search query. Connected providers use their provider-specific syntax, while Nylas Agent Accounts use Nylas full-text search syntax. The query parameters that you can use alongside `search_query_native` depend on the provider:  - **Google**: `in`, `limit`, and `page_token` - **Microsoft**: `in`, `limit`, and `page_token` - **IMAP/Yahoo/iCloud**: Any parameter - **EWS**: Any parameter _except_ `thread_id` - **Nylas Agent Accounts**: Any other parameter supported for Agent Accounts by this endpoint  For an overview of searching messages and threads with `search_query_native` across providers, see [Searching with Nylas](/docs/dev-guide/best-practices/search/#search-messages-and-threads-using-search_query_native). If you're using a Nylas Agent Account, see [Email search for Agent Accounts](/docs/v3/agent-accounts/email-search/) for the complete Nylas search syntax, examples, and limits.")] = None,
        select: Annotated[Optional[StrictStr], Field(description="Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.")] = None,
        shared_from: Annotated[Optional[StrictStr], Field(description="(Microsoft only) When provided, Nylas returns items that were shared from the specified email address. It also accepts grant ID. This parameter only accepts single email address or grant ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information.")] = None,
        starred: Annotated[Optional[StrictBool], Field(description="Filter for threads that contain one or more starred messages.")] = None,
        subject: Annotated[Optional[StrictStr], Field(description="Return threads that contain messages with a matching subject. This filter is case-sensitive and returns partial matches.")] = None,
        to: Annotated[Optional[StrictStr], Field(description="Filter for threads that contain messages sent to the specified email address.  For Microsoft grants, Nylas sometimes doesn't return messages that satisfy the conditions of this query parameter. This is because of a limitation on the provider. Instead, you can use the `thread_id` to retrieve a specific conversation.")] = None,
        unread: Annotated[Optional[StrictBool], Field(description="Filter for threads that contain one or more unread messages.")] = None,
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
    ) -> InlineObject44:
        """Return all threads (synchronous)

        Synchronous variant of :meth:`get_threads`. It calls the asynchronous
        method and blocks until it completes.
        """ # noqa: E501
        return run_sync(
            self.get_threads(
                grant_id=grant_id,
                any_email=any_email,
                bcc=bcc,
                cc=cc,
                var_from=var_from,
                has_attachment=has_attachment,
                var_in=var_in,
                earliest_message_date=earliest_message_date,
                latest_message_after=latest_message_after,
                latest_message_before=latest_message_before,
                limit=limit,
                page_token=page_token,
                search_query_native=search_query_native,
                select=select,
                shared_from=shared_from,
                starred=starred,
                subject=subject,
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
    def get_threads_sync_with_http_info(
        self,
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.")],
        any_email: Annotated[Optional[StrictStr], Field(description="Filter for threads that contain messages sent to or received from the email addresses in the comma-separated list. You may specify a maximum of 25 email addresses per query.")] = None,
        bcc: Annotated[Optional[StrictStr], Field(description="Filter for threads that contain messages BCC'd to the specified email address. Because most SMTP gateways remove BCC information from sent messages, any messages that Nylas returns are likely sent from the parent account.  For Microsoft grants, Nylas sometimes doesn't return messages that satisfy the conditions of this query parameter. This is because of a limitation on the provider. Instead, you can use the `thread_id` to retrieve a specific conversation.")] = None,
        cc: Annotated[Optional[StrictStr], Field(description="Filter for threads that contain messages CC'd to the specified email address.  For Microsoft grants, Nylas sometimes doesn't return messages that satisfy the conditions of this query parameter. This is because of a limitation on the provider. Instead, you can use the `thread_id` to retrieve a specific conversation.")] = None,
        var_from: Annotated[Optional[StrictStr], Field(description="Filter for threads that include messages sent from the specified email address. If you want to filter for threads that include messages sent from the current grant, use the `in` query parameter and specify the Sent folder instead.  For Microsoft grants, Nylas sometimes doesn't return messages that satisfy the conditions of this query parameter. This is because of a limitation on the provider. Instead, you can use the `thread_id` to retrieve a specific conversation.")] = None,
        has_attachment: Annotated[Optional[StrictBool], Field(description="When `true`, filters for threads that include attachments.")] = None,
        var_in: Annotated[Optional[StrictStr], Field(description="Return messages in the specified folder or label, by folder ID. Required when using `shared_from`.")] = None,
        earliest_message_date: Annotated[Optional[StrictInt], Field(description="(Agent Accounts only) Filter for threads whose earliest message was sent or received at or after the specified time, in Unix timestamp format. Other providers return a `400` error.")] = None,
        latest_message_after: Annotated[Optional[StrictInt], Field(description="Filter for threads whose most recent message was received after the specified time, in Unix timestamp format.")] = None,
        latest_message_before: Annotated[Optional[StrictInt], Field(description="Filter for threads whose most recent message was received before the specified time, in Unix timestamp format.")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=50, strict=True)]], Field(description="The maximum number of objects to return. See [pagination](/docs/reference/api/#pagination) for more information.")] = None,
        page_token: Annotated[Optional[StrictStr], Field(description="An identifier that specifies which page of data to return. You can get this value from the `next_cursor` response field. See [Pagination](/docs/reference/api/#pagination) for more information.")] = None,
        search_query_native: Annotated[Optional[StrictStr], Field(description="Specify a URL-encoded search query. Connected providers use their provider-specific syntax, while Nylas Agent Accounts use Nylas full-text search syntax. The query parameters that you can use alongside `search_query_native` depend on the provider:  - **Google**: `in`, `limit`, and `page_token` - **Microsoft**: `in`, `limit`, and `page_token` - **IMAP/Yahoo/iCloud**: Any parameter - **EWS**: Any parameter _except_ `thread_id` - **Nylas Agent Accounts**: Any other parameter supported for Agent Accounts by this endpoint  For an overview of searching messages and threads with `search_query_native` across providers, see [Searching with Nylas](/docs/dev-guide/best-practices/search/#search-messages-and-threads-using-search_query_native). If you're using a Nylas Agent Account, see [Email search for Agent Accounts](/docs/v3/agent-accounts/email-search/) for the complete Nylas search syntax, examples, and limits.")] = None,
        select: Annotated[Optional[StrictStr], Field(description="Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.")] = None,
        shared_from: Annotated[Optional[StrictStr], Field(description="(Microsoft only) When provided, Nylas returns items that were shared from the specified email address. It also accepts grant ID. This parameter only accepts single email address or grant ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information.")] = None,
        starred: Annotated[Optional[StrictBool], Field(description="Filter for threads that contain one or more starred messages.")] = None,
        subject: Annotated[Optional[StrictStr], Field(description="Return threads that contain messages with a matching subject. This filter is case-sensitive and returns partial matches.")] = None,
        to: Annotated[Optional[StrictStr], Field(description="Filter for threads that contain messages sent to the specified email address.  For Microsoft grants, Nylas sometimes doesn't return messages that satisfy the conditions of this query parameter. This is because of a limitation on the provider. Instead, you can use the `thread_id` to retrieve a specific conversation.")] = None,
        unread: Annotated[Optional[StrictBool], Field(description="Filter for threads that contain one or more unread messages.")] = None,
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
    ) -> ApiResponse[InlineObject44]:
        """Return all threads (synchronous)

        Synchronous variant of :meth:`get_threads_with_http_info`. It calls the
        asynchronous method and blocks until it completes.
        """ # noqa: E501
        return run_sync(
            self.get_threads_with_http_info(
                grant_id=grant_id,
                any_email=any_email,
                bcc=bcc,
                cc=cc,
                var_from=var_from,
                has_attachment=has_attachment,
                var_in=var_in,
                earliest_message_date=earliest_message_date,
                latest_message_after=latest_message_after,
                latest_message_before=latest_message_before,
                limit=limit,
                page_token=page_token,
                search_query_native=search_query_native,
                select=select,
                shared_from=shared_from,
                starred=starred,
                subject=subject,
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
    def get_threads_sync_without_preload_content(
        self,
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. You can also use the email address associated with the grant, or use `/me/` to refer to the grant associated with an access token.")],
        any_email: Annotated[Optional[StrictStr], Field(description="Filter for threads that contain messages sent to or received from the email addresses in the comma-separated list. You may specify a maximum of 25 email addresses per query.")] = None,
        bcc: Annotated[Optional[StrictStr], Field(description="Filter for threads that contain messages BCC'd to the specified email address. Because most SMTP gateways remove BCC information from sent messages, any messages that Nylas returns are likely sent from the parent account.  For Microsoft grants, Nylas sometimes doesn't return messages that satisfy the conditions of this query parameter. This is because of a limitation on the provider. Instead, you can use the `thread_id` to retrieve a specific conversation.")] = None,
        cc: Annotated[Optional[StrictStr], Field(description="Filter for threads that contain messages CC'd to the specified email address.  For Microsoft grants, Nylas sometimes doesn't return messages that satisfy the conditions of this query parameter. This is because of a limitation on the provider. Instead, you can use the `thread_id` to retrieve a specific conversation.")] = None,
        var_from: Annotated[Optional[StrictStr], Field(description="Filter for threads that include messages sent from the specified email address. If you want to filter for threads that include messages sent from the current grant, use the `in` query parameter and specify the Sent folder instead.  For Microsoft grants, Nylas sometimes doesn't return messages that satisfy the conditions of this query parameter. This is because of a limitation on the provider. Instead, you can use the `thread_id` to retrieve a specific conversation.")] = None,
        has_attachment: Annotated[Optional[StrictBool], Field(description="When `true`, filters for threads that include attachments.")] = None,
        var_in: Annotated[Optional[StrictStr], Field(description="Return messages in the specified folder or label, by folder ID. Required when using `shared_from`.")] = None,
        earliest_message_date: Annotated[Optional[StrictInt], Field(description="(Agent Accounts only) Filter for threads whose earliest message was sent or received at or after the specified time, in Unix timestamp format. Other providers return a `400` error.")] = None,
        latest_message_after: Annotated[Optional[StrictInt], Field(description="Filter for threads whose most recent message was received after the specified time, in Unix timestamp format.")] = None,
        latest_message_before: Annotated[Optional[StrictInt], Field(description="Filter for threads whose most recent message was received before the specified time, in Unix timestamp format.")] = None,
        limit: Annotated[Optional[Annotated[int, Field(le=50, strict=True)]], Field(description="The maximum number of objects to return. See [pagination](/docs/reference/api/#pagination) for more information.")] = None,
        page_token: Annotated[Optional[StrictStr], Field(description="An identifier that specifies which page of data to return. You can get this value from the `next_cursor` response field. See [Pagination](/docs/reference/api/#pagination) for more information.")] = None,
        search_query_native: Annotated[Optional[StrictStr], Field(description="Specify a URL-encoded search query. Connected providers use their provider-specific syntax, while Nylas Agent Accounts use Nylas full-text search syntax. The query parameters that you can use alongside `search_query_native` depend on the provider:  - **Google**: `in`, `limit`, and `page_token` - **Microsoft**: `in`, `limit`, and `page_token` - **IMAP/Yahoo/iCloud**: Any parameter - **EWS**: Any parameter _except_ `thread_id` - **Nylas Agent Accounts**: Any other parameter supported for Agent Accounts by this endpoint  For an overview of searching messages and threads with `search_query_native` across providers, see [Searching with Nylas](/docs/dev-guide/best-practices/search/#search-messages-and-threads-using-search_query_native). If you're using a Nylas Agent Account, see [Email search for Agent Accounts](/docs/v3/agent-accounts/email-search/) for the complete Nylas search syntax, examples, and limits.")] = None,
        select: Annotated[Optional[StrictStr], Field(description="Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.")] = None,
        shared_from: Annotated[Optional[StrictStr], Field(description="(Microsoft only) When provided, Nylas returns items that were shared from the specified email address. It also accepts grant ID. This parameter only accepts single email address or grant ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information.")] = None,
        starred: Annotated[Optional[StrictBool], Field(description="Filter for threads that contain one or more starred messages.")] = None,
        subject: Annotated[Optional[StrictStr], Field(description="Return threads that contain messages with a matching subject. This filter is case-sensitive and returns partial matches.")] = None,
        to: Annotated[Optional[StrictStr], Field(description="Filter for threads that contain messages sent to the specified email address.  For Microsoft grants, Nylas sometimes doesn't return messages that satisfy the conditions of this query parameter. This is because of a limitation on the provider. Instead, you can use the `thread_id` to retrieve a specific conversation.")] = None,
        unread: Annotated[Optional[StrictBool], Field(description="Filter for threads that contain one or more unread messages.")] = None,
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
        """Return all threads (synchronous)

        Synchronous variant of :meth:`get_threads_without_preload_content`. It calls
        the asynchronous method and blocks until it completes.
        """ # noqa: E501
        return run_sync(
            self.get_threads_without_preload_content(
                grant_id=grant_id,
                any_email=any_email,
                bcc=bcc,
                cc=cc,
                var_from=var_from,
                has_attachment=has_attachment,
                var_in=var_in,
                earliest_message_date=earliest_message_date,
                latest_message_after=latest_message_after,
                latest_message_before=latest_message_before,
                limit=limit,
                page_token=page_token,
                search_query_native=search_query_native,
                select=select,
                shared_from=shared_from,
                starred=starred,
                subject=subject,
                to=to,
                unread=unread,
                _request_timeout=_request_timeout,
                _request_auth=_request_auth,
                _content_type=_content_type,
                _headers=_headers,
                _host_index=_host_index,
            )
        )


    def _get_threads_serialize(
        self,
        grant_id,
        any_email,
        bcc,
        cc,
        var_from,
        has_attachment,
        var_in,
        earliest_message_date,
        latest_message_after,
        latest_message_before,
        limit,
        page_token,
        search_query_native,
        select,
        shared_from,
        starred,
        subject,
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
            
        if var_from is not None:
            
            _query_params.append(('from', var_from))
            
        if has_attachment is not None:
            
            _query_params.append(('has_attachment', has_attachment))
            
        if var_in is not None:
            
            _query_params.append(('in', var_in))
            
        if earliest_message_date is not None:
            
            _query_params.append(('earliest_message_date', earliest_message_date))
            
        if latest_message_after is not None:
            
            _query_params.append(('latest_message_after', latest_message_after))
            
        if latest_message_before is not None:
            
            _query_params.append(('latest_message_before', latest_message_before))
            
        if limit is not None:
            
            _query_params.append(('limit', limit))
            
        if page_token is not None:
            
            _query_params.append(('page_token', page_token))
            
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
            resource_path='/v3/grants/{grant_id}/threads',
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
    async def get_threads_id(
        self,
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.")],
        thread_id: Annotated[StrictStr, Field(description="ID of the thread to access. Nylas recommends you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`).")],
        select: Annotated[Optional[StrictStr], Field(description="Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.")] = None,
        shared_folder_id: Annotated[Optional[StrictStr], Field(description="(Microsoft only) When provided, Nylas returns items from the specified shared folder ID. Required when using `shared_from`. This parameter only accepts a single folder ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information.")] = None,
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
    ) -> InlineObject45:
        """Return a thread

        Returns the specified thread.

        :param grant_id: ID of the grant to access. Use `/me/` to refer to the grant associated with an access token. (required)
        :type grant_id: str
        :param thread_id: ID of the thread to access. Nylas recommends you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`). (required)
        :type thread_id: str
        :param select: Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.
        :type select: str
        :param shared_folder_id: (Microsoft only) When provided, Nylas returns items from the specified shared folder ID. Required when using `shared_from`. This parameter only accepts a single folder ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information.
        :type shared_folder_id: str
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

        _param = self._get_threads_id_serialize(
            grant_id=grant_id,
            thread_id=thread_id,
            select=select,
            shared_folder_id=shared_folder_id,
            shared_from=shared_from,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "InlineObject45",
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
    async def get_threads_id_with_http_info(
        self,
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.")],
        thread_id: Annotated[StrictStr, Field(description="ID of the thread to access. Nylas recommends you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`).")],
        select: Annotated[Optional[StrictStr], Field(description="Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.")] = None,
        shared_folder_id: Annotated[Optional[StrictStr], Field(description="(Microsoft only) When provided, Nylas returns items from the specified shared folder ID. Required when using `shared_from`. This parameter only accepts a single folder ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information.")] = None,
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
    ) -> ApiResponse[InlineObject45]:
        """Return a thread

        Returns the specified thread.

        :param grant_id: ID of the grant to access. Use `/me/` to refer to the grant associated with an access token. (required)
        :type grant_id: str
        :param thread_id: ID of the thread to access. Nylas recommends you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`). (required)
        :type thread_id: str
        :param select: Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.
        :type select: str
        :param shared_folder_id: (Microsoft only) When provided, Nylas returns items from the specified shared folder ID. Required when using `shared_from`. This parameter only accepts a single folder ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information.
        :type shared_folder_id: str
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

        _param = self._get_threads_id_serialize(
            grant_id=grant_id,
            thread_id=thread_id,
            select=select,
            shared_folder_id=shared_folder_id,
            shared_from=shared_from,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "InlineObject45",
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
    async def get_threads_id_without_preload_content(
        self,
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.")],
        thread_id: Annotated[StrictStr, Field(description="ID of the thread to access. Nylas recommends you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`).")],
        select: Annotated[Optional[StrictStr], Field(description="Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.")] = None,
        shared_folder_id: Annotated[Optional[StrictStr], Field(description="(Microsoft only) When provided, Nylas returns items from the specified shared folder ID. Required when using `shared_from`. This parameter only accepts a single folder ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information.")] = None,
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
        """Return a thread

        Returns the specified thread.

        :param grant_id: ID of the grant to access. Use `/me/` to refer to the grant associated with an access token. (required)
        :type grant_id: str
        :param thread_id: ID of the thread to access. Nylas recommends you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`). (required)
        :type thread_id: str
        :param select: Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.
        :type select: str
        :param shared_folder_id: (Microsoft only) When provided, Nylas returns items from the specified shared folder ID. Required when using `shared_from`. This parameter only accepts a single folder ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information.
        :type shared_folder_id: str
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

        _param = self._get_threads_id_serialize(
            grant_id=grant_id,
            thread_id=thread_id,
            select=select,
            shared_folder_id=shared_folder_id,
            shared_from=shared_from,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "InlineObject45",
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
    def get_threads_id_sync(
        self,
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.")],
        thread_id: Annotated[StrictStr, Field(description="ID of the thread to access. Nylas recommends you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`).")],
        select: Annotated[Optional[StrictStr], Field(description="Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.")] = None,
        shared_folder_id: Annotated[Optional[StrictStr], Field(description="(Microsoft only) When provided, Nylas returns items from the specified shared folder ID. Required when using `shared_from`. This parameter only accepts a single folder ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information.")] = None,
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
    ) -> InlineObject45:
        """Return a thread (synchronous)

        Synchronous variant of :meth:`get_threads_id`. It calls the asynchronous
        method and blocks until it completes.
        """ # noqa: E501
        return run_sync(
            self.get_threads_id(
                grant_id=grant_id,
                thread_id=thread_id,
                select=select,
                shared_folder_id=shared_folder_id,
                shared_from=shared_from,
                _request_timeout=_request_timeout,
                _request_auth=_request_auth,
                _content_type=_content_type,
                _headers=_headers,
                _host_index=_host_index,
            )
        )


    @validate_call
    def get_threads_id_sync_with_http_info(
        self,
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.")],
        thread_id: Annotated[StrictStr, Field(description="ID of the thread to access. Nylas recommends you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`).")],
        select: Annotated[Optional[StrictStr], Field(description="Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.")] = None,
        shared_folder_id: Annotated[Optional[StrictStr], Field(description="(Microsoft only) When provided, Nylas returns items from the specified shared folder ID. Required when using `shared_from`. This parameter only accepts a single folder ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information.")] = None,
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
    ) -> ApiResponse[InlineObject45]:
        """Return a thread (synchronous)

        Synchronous variant of :meth:`get_threads_id_with_http_info`. It calls the
        asynchronous method and blocks until it completes.
        """ # noqa: E501
        return run_sync(
            self.get_threads_id_with_http_info(
                grant_id=grant_id,
                thread_id=thread_id,
                select=select,
                shared_folder_id=shared_folder_id,
                shared_from=shared_from,
                _request_timeout=_request_timeout,
                _request_auth=_request_auth,
                _content_type=_content_type,
                _headers=_headers,
                _host_index=_host_index,
            )
        )


    @validate_call
    def get_threads_id_sync_without_preload_content(
        self,
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.")],
        thread_id: Annotated[StrictStr, Field(description="ID of the thread to access. Nylas recommends you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`).")],
        select: Annotated[Optional[StrictStr], Field(description="Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,updated_at`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.")] = None,
        shared_folder_id: Annotated[Optional[StrictStr], Field(description="(Microsoft only) When provided, Nylas returns items from the specified shared folder ID. Required when using `shared_from`. This parameter only accepts a single folder ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information.")] = None,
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
        """Return a thread (synchronous)

        Synchronous variant of :meth:`get_threads_id_without_preload_content`. It calls
        the asynchronous method and blocks until it completes.
        """ # noqa: E501
        return run_sync(
            self.get_threads_id_without_preload_content(
                grant_id=grant_id,
                thread_id=thread_id,
                select=select,
                shared_folder_id=shared_folder_id,
                shared_from=shared_from,
                _request_timeout=_request_timeout,
                _request_auth=_request_auth,
                _content_type=_content_type,
                _headers=_headers,
                _host_index=_host_index,
            )
        )


    def _get_threads_id_serialize(
        self,
        grant_id,
        thread_id,
        select,
        shared_folder_id,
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
        if thread_id is not None:
            _path_params['thread_id'] = thread_id
        # process the query parameters
        if select is not None:
            
            _query_params.append(('select', select))
            
        if shared_folder_id is not None:
            
            _query_params.append(('shared_folder_id', shared_folder_id))
            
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
            resource_path='/v3/grants/{grant_id}/threads/{thread_id}',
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
    async def put_threads_id(
        self,
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.")],
        thread_id: Annotated[StrictStr, Field(description="ID of the thread to access. Nylas recommends you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`).")],
        select: Annotated[Optional[StrictStr], Field(description="Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,starred`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.  Agent Accounts return the full thread object.")] = None,
        shared_folder_id: Annotated[Optional[StrictStr], Field(description="(Microsoft only) When provided, Nylas returns items from the specified shared folder ID. Required when using `shared_from`. This parameter only accepts a single folder ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information.")] = None,
        shared_from: Annotated[Optional[StrictStr], Field(description="(Microsoft only) When provided, Nylas returns items that were shared from the specified email address. It also accepts grant ID. This parameter only accepts single email address or grant ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information.")] = None,
        update_thread_payload: Optional[UpdateThreadPayload] = None,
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
    ) -> InlineObject45:
        """Update a thread

        Updates the specified thread.  When you make a `PUT` request, Nylas replaces all data in the nested object with the information included in your request. For more information, see [Updating objects](/docs/reference/api/#updating-objects).

        :param grant_id: ID of the grant to access. Use `/me/` to refer to the grant associated with an access token. (required)
        :type grant_id: str
        :param thread_id: ID of the thread to access. Nylas recommends you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`). (required)
        :type thread_id: str
        :param select: Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,starred`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.  Agent Accounts return the full thread object.
        :type select: str
        :param shared_folder_id: (Microsoft only) When provided, Nylas returns items from the specified shared folder ID. Required when using `shared_from`. This parameter only accepts a single folder ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information.
        :type shared_folder_id: str
        :param shared_from: (Microsoft only) When provided, Nylas returns items that were shared from the specified email address. It also accepts grant ID. This parameter only accepts single email address or grant ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information.
        :type shared_from: str
        :param update_thread_payload:
        :type update_thread_payload: UpdateThreadPayload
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

        _param = self._put_threads_id_serialize(
            grant_id=grant_id,
            thread_id=thread_id,
            select=select,
            shared_folder_id=shared_folder_id,
            shared_from=shared_from,
            update_thread_payload=update_thread_payload,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "InlineObject45",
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
    async def put_threads_id_with_http_info(
        self,
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.")],
        thread_id: Annotated[StrictStr, Field(description="ID of the thread to access. Nylas recommends you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`).")],
        select: Annotated[Optional[StrictStr], Field(description="Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,starred`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.  Agent Accounts return the full thread object.")] = None,
        shared_folder_id: Annotated[Optional[StrictStr], Field(description="(Microsoft only) When provided, Nylas returns items from the specified shared folder ID. Required when using `shared_from`. This parameter only accepts a single folder ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information.")] = None,
        shared_from: Annotated[Optional[StrictStr], Field(description="(Microsoft only) When provided, Nylas returns items that were shared from the specified email address. It also accepts grant ID. This parameter only accepts single email address or grant ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information.")] = None,
        update_thread_payload: Optional[UpdateThreadPayload] = None,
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
    ) -> ApiResponse[InlineObject45]:
        """Update a thread

        Updates the specified thread.  When you make a `PUT` request, Nylas replaces all data in the nested object with the information included in your request. For more information, see [Updating objects](/docs/reference/api/#updating-objects).

        :param grant_id: ID of the grant to access. Use `/me/` to refer to the grant associated with an access token. (required)
        :type grant_id: str
        :param thread_id: ID of the thread to access. Nylas recommends you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`). (required)
        :type thread_id: str
        :param select: Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,starred`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.  Agent Accounts return the full thread object.
        :type select: str
        :param shared_folder_id: (Microsoft only) When provided, Nylas returns items from the specified shared folder ID. Required when using `shared_from`. This parameter only accepts a single folder ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information.
        :type shared_folder_id: str
        :param shared_from: (Microsoft only) When provided, Nylas returns items that were shared from the specified email address. It also accepts grant ID. This parameter only accepts single email address or grant ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information.
        :type shared_from: str
        :param update_thread_payload:
        :type update_thread_payload: UpdateThreadPayload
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

        _param = self._put_threads_id_serialize(
            grant_id=grant_id,
            thread_id=thread_id,
            select=select,
            shared_folder_id=shared_folder_id,
            shared_from=shared_from,
            update_thread_payload=update_thread_payload,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "InlineObject45",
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
    async def put_threads_id_without_preload_content(
        self,
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.")],
        thread_id: Annotated[StrictStr, Field(description="ID of the thread to access. Nylas recommends you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`).")],
        select: Annotated[Optional[StrictStr], Field(description="Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,starred`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.  Agent Accounts return the full thread object.")] = None,
        shared_folder_id: Annotated[Optional[StrictStr], Field(description="(Microsoft only) When provided, Nylas returns items from the specified shared folder ID. Required when using `shared_from`. This parameter only accepts a single folder ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information.")] = None,
        shared_from: Annotated[Optional[StrictStr], Field(description="(Microsoft only) When provided, Nylas returns items that were shared from the specified email address. It also accepts grant ID. This parameter only accepts single email address or grant ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information.")] = None,
        update_thread_payload: Optional[UpdateThreadPayload] = None,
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
        """Update a thread

        Updates the specified thread.  When you make a `PUT` request, Nylas replaces all data in the nested object with the information included in your request. For more information, see [Updating objects](/docs/reference/api/#updating-objects).

        :param grant_id: ID of the grant to access. Use `/me/` to refer to the grant associated with an access token. (required)
        :type grant_id: str
        :param thread_id: ID of the thread to access. Nylas recommends you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`). (required)
        :type thread_id: str
        :param select: Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,starred`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.  Agent Accounts return the full thread object.
        :type select: str
        :param shared_folder_id: (Microsoft only) When provided, Nylas returns items from the specified shared folder ID. Required when using `shared_from`. This parameter only accepts a single folder ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information.
        :type shared_folder_id: str
        :param shared_from: (Microsoft only) When provided, Nylas returns items that were shared from the specified email address. It also accepts grant ID. This parameter only accepts single email address or grant ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information.
        :type shared_from: str
        :param update_thread_payload:
        :type update_thread_payload: UpdateThreadPayload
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

        _param = self._put_threads_id_serialize(
            grant_id=grant_id,
            thread_id=thread_id,
            select=select,
            shared_folder_id=shared_folder_id,
            shared_from=shared_from,
            update_thread_payload=update_thread_payload,
            _request_auth=_request_auth,
            _content_type=_content_type,
            _headers=_headers,
            _host_index=_host_index
        )

        _response_types_map: Dict[str, Optional[str]] = {
            '200': "InlineObject45",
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
    def put_threads_id_sync(
        self,
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.")],
        thread_id: Annotated[StrictStr, Field(description="ID of the thread to access. Nylas recommends you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`).")],
        select: Annotated[Optional[StrictStr], Field(description="Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,starred`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.  Agent Accounts return the full thread object.")] = None,
        shared_folder_id: Annotated[Optional[StrictStr], Field(description="(Microsoft only) When provided, Nylas returns items from the specified shared folder ID. Required when using `shared_from`. This parameter only accepts a single folder ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information.")] = None,
        shared_from: Annotated[Optional[StrictStr], Field(description="(Microsoft only) When provided, Nylas returns items that were shared from the specified email address. It also accepts grant ID. This parameter only accepts single email address or grant ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information.")] = None,
        update_thread_payload: Optional[UpdateThreadPayload] = None,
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
    ) -> InlineObject45:
        """Update a thread (synchronous)

        Synchronous variant of :meth:`put_threads_id`. It calls the asynchronous
        method and blocks until it completes.
        """ # noqa: E501
        return run_sync(
            self.put_threads_id(
                grant_id=grant_id,
                thread_id=thread_id,
                select=select,
                shared_folder_id=shared_folder_id,
                shared_from=shared_from,
                update_thread_payload=update_thread_payload,
                _request_timeout=_request_timeout,
                _request_auth=_request_auth,
                _content_type=_content_type,
                _headers=_headers,
                _host_index=_host_index,
            )
        )


    @validate_call
    def put_threads_id_sync_with_http_info(
        self,
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.")],
        thread_id: Annotated[StrictStr, Field(description="ID of the thread to access. Nylas recommends you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`).")],
        select: Annotated[Optional[StrictStr], Field(description="Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,starred`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.  Agent Accounts return the full thread object.")] = None,
        shared_folder_id: Annotated[Optional[StrictStr], Field(description="(Microsoft only) When provided, Nylas returns items from the specified shared folder ID. Required when using `shared_from`. This parameter only accepts a single folder ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information.")] = None,
        shared_from: Annotated[Optional[StrictStr], Field(description="(Microsoft only) When provided, Nylas returns items that were shared from the specified email address. It also accepts grant ID. This parameter only accepts single email address or grant ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information.")] = None,
        update_thread_payload: Optional[UpdateThreadPayload] = None,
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
    ) -> ApiResponse[InlineObject45]:
        """Update a thread (synchronous)

        Synchronous variant of :meth:`put_threads_id_with_http_info`. It calls the
        asynchronous method and blocks until it completes.
        """ # noqa: E501
        return run_sync(
            self.put_threads_id_with_http_info(
                grant_id=grant_id,
                thread_id=thread_id,
                select=select,
                shared_folder_id=shared_folder_id,
                shared_from=shared_from,
                update_thread_payload=update_thread_payload,
                _request_timeout=_request_timeout,
                _request_auth=_request_auth,
                _content_type=_content_type,
                _headers=_headers,
                _host_index=_host_index,
            )
        )


    @validate_call
    def put_threads_id_sync_without_preload_content(
        self,
        grant_id: Annotated[StrictStr, Field(description="ID of the grant to access. Use `/me/` to refer to the grant associated with an access token.")],
        thread_id: Annotated[StrictStr, Field(description="ID of the thread to access. Nylas recommends you URL-encode this field, or you might receive a [`404` error](/docs/api/errors/400-response/) if the ID contains special characters (for example, `#`).")],
        select: Annotated[Optional[StrictStr], Field(description="Specify fields that you want Nylas to return, as a comma-separated list (for example, `select=id,starred`). This allows you to receive only the portion of object data that you're interested in. You can use `select` to optimize response size and reduce latency by limiting queries to only the information that you need.  Agent Accounts return the full thread object.")] = None,
        shared_folder_id: Annotated[Optional[StrictStr], Field(description="(Microsoft only) When provided, Nylas returns items from the specified shared folder ID. Required when using `shared_from`. This parameter only accepts a single folder ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information.")] = None,
        shared_from: Annotated[Optional[StrictStr], Field(description="(Microsoft only) When provided, Nylas returns items that were shared from the specified email address. It also accepts grant ID. This parameter only accepts single email address or grant ID. Check out the [Shared folders](/docs/provider-guides/microsoft/shared-folders) guide for more information.")] = None,
        update_thread_payload: Optional[UpdateThreadPayload] = None,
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
        """Update a thread (synchronous)

        Synchronous variant of :meth:`put_threads_id_without_preload_content`. It calls
        the asynchronous method and blocks until it completes.
        """ # noqa: E501
        return run_sync(
            self.put_threads_id_without_preload_content(
                grant_id=grant_id,
                thread_id=thread_id,
                select=select,
                shared_folder_id=shared_folder_id,
                shared_from=shared_from,
                update_thread_payload=update_thread_payload,
                _request_timeout=_request_timeout,
                _request_auth=_request_auth,
                _content_type=_content_type,
                _headers=_headers,
                _host_index=_host_index,
            )
        )


    def _put_threads_id_serialize(
        self,
        grant_id,
        thread_id,
        select,
        shared_folder_id,
        shared_from,
        update_thread_payload,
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
        if thread_id is not None:
            _path_params['thread_id'] = thread_id
        # process the query parameters
        if select is not None:
            
            _query_params.append(('select', select))
            
        if shared_folder_id is not None:
            
            _query_params.append(('shared_folder_id', shared_folder_id))
            
        if shared_from is not None:
            
            _query_params.append(('shared_from', shared_from))
            
        # process the header parameters
        # process the form parameters
        # process the body parameter
        if update_thread_payload is not None:
            _body_params = update_thread_payload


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
            resource_path='/v3/grants/{grant_id}/threads/{thread_id}',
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


