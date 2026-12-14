import msal

from FlaskWebProject import app
from FlaskWebProject.views import _load_cache, _save_cache
from flask import session


def test_load_cache_when_session_is_empty():
    with app.test_request_context(): # Creates a simulated Flask request, giving access to the session without starting a web server
        cache = _load_cache() # Executes function

        assert isinstance(cache, msal.SerializableTokenCache) # Verifies that it returns an MSAL cache object
        assert cache.serialize() == "{}" # Checks that the cache is empty.

def test_load_cache_when_session_exists():
    with app.test_request_context():
        original_cache = msal.SerializableTokenCache() # Creates an empty MSAL cache.
        session["token_cache"] = original_cache.serialize() # Serializes it and stores it in the Flask session.

        restored_cache = _load_cache() # Calls _load_cache().

        assert isinstance(restored_cache, msal.SerializableTokenCache) # Verify that _load_cache() returned an MSAL SerializableTokenCache object.
        assert restored_cache.serialize() == original_cache.serialize() # Verifies that the restored empty cache matches the original empty cache.

def test_save_cache_when_unchanged():
    with app.test_request_context():
        cache = msal.SerializableTokenCache() # Creates a new, unchanged MSAL cache.

        _save_cache(cache) # Calls _save_cache().

        assert "token_cache" not in session # Checks that nothing was written to the Flask session.

def test_save_cache_when_changed():
    with app.test_request_context():
        cache = msal.SerializableTokenCache() # Creates an empty cache

        cache.has_state_changed = True # Simulate a modified cache without using real tokens.

        _save_cache(cache) # Calls the function.

        assert "token_cache" in session # Verifies that the cache was saved in the Flask session
        assert session["token_cache"] == cache.serialize() # Verifies that the saved value matches the serialized cache
