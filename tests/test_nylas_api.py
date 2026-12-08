import unittest
from unittest.mock import patch

import requests

from nylas_api import list_messages, get_message, send_message, update_message, delete_message


class MessageTests(unittest.TestCase):
    @patch("nylas_api.requests.request")
    def test_list_preserves_response_and_query(self, request):
        response = request.return_value
        response.status_code = 200
        response.content = b'{}'
        response.headers = {"Content-Type": "application/json"}
        response.json.return_value = {"data": [], "next_cursor": "abc"}
        result = list_messages("test-key", "grant", params={"unread": False, "limit": 10, "ignored": None}, region="eu")
        self.assertEqual(result, {"data": [], "next_cursor": "abc"})
        args = request.call_args.kwargs
        self.assertEqual(args["url"], "https://api.eu.nylas.com/v3/grants/grant/messages")
        self.assertEqual(args["params"], {"unread": "false", "limit": 10})
        self.assertEqual(args["headers"]["Authorization"], "Bearer test-key")
        self.assertFalse(args["allow_redirects"])

    @patch("nylas_api.requests.request")
    def test_message_routes(self, request):
        response = request.return_value
        response.status_code = 204
        response.content = b""
        base = "https://api.us.nylas.com/v3/grants/g/messages"
        self.assertIsNone(get_message("key", "g", "a/b"))
        self.assertEqual(request.call_args.kwargs["url"], base + "/a%2Fb")
        send_message("key", "g", {"subject": "test"})
        self.assertEqual(request.call_args.kwargs["method"], "POST")
        self.assertEqual(request.call_args.kwargs["url"], base + "/send")
        self.assertEqual(request.call_args.kwargs["json"], {"subject": "test"})
        update_message("key", "g", "m", {"unread": False})
        self.assertEqual(request.call_args.kwargs["method"], "PUT")
        delete_message("key", "g", "m", hard_delete=True)
        self.assertEqual(request.call_args.kwargs["method"], "DELETE")
        self.assertEqual(request.call_args.kwargs["params"], {"hard_delete": "true"})

    @patch("nylas_api.requests.request")
    def test_http_error_is_preserved(self, request):
        response = requests.Response()
        response.status_code = 429
        response._content = b'{"error":{"message":"Rate limited"}}'
        request.return_value = response
        with self.assertRaises(requests.HTTPError) as ctx:
            list_messages("key", "g")
        self.assertIs(ctx.exception.response, response)

if __name__ == "__main__":
    unittest.main()
