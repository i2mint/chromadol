"""A string is a value too: the document of the record."""

from chromadol import ChromaClient


def test_a_string_is_written_as_the_document(tmp_path):
    collection = ChromaClient(str(tmp_path))["strings"]
    collection["cake"] = {"documents": "a cake", "metadatas": {"by": "me"}}
    collection["cake"] = "a different cake"
    assert collection["cake"]["documents"] == ["a different cake"]
    assert collection["cake"]["metadatas"] == [{"by": "me"}]
