"""An id that is not in the collection is an absent key."""

import chromadb
import pytest

from chromadol.base import ChromaCollection, ChromaDocuments


@pytest.fixture
def collection(tmp_path):
    client = chromadb.PersistentClient(str(tmp_path))
    c = client.create_collection("absent_ids", embedding_function=None)
    c.add(
        ids=["a", "b"],
        documents=["doc a", "doc b"],
        embeddings=[[0.0, 1.0], [1.0, 0.0]],
    )
    return c


@pytest.mark.parametrize("cls", [ChromaCollection, ChromaDocuments])
def test_an_absent_id_is_a_missing_key(collection, cls):
    s = cls(collection)
    assert "a" in s and "nope" not in s
    assert s.get("nope", "default") == "default"
    with pytest.raises(KeyError):
        s["nope"]


def test_a_present_id_is_read_as_before(collection):
    assert ChromaCollection(collection)["a"]["documents"] == ["doc a"]
    assert ChromaDocuments(collection)["a"] == ["doc a"]


def test_a_list_of_ids_gives_the_records_that_exist(collection):
    s = ChromaCollection(collection)
    assert s[["a", "nope"]]["ids"] == ["a"]
    assert s[["nope"]]["ids"] == []
    assert ["a", "nope"] in s
