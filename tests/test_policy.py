"""发布策略回归：release deleted 不应按发布通告。"""

from ErisPulse_GitHubWebhook.policy import decide


def test_release_deleted_is_skipped():
    p = decide("release", {"action": "deleted"})
    assert p.skip is True


def test_release_published_still_announces():
    p = decide("release", {"action": "published"})
    assert p.skip is False
    assert p.variant == "full"
    assert p.announce is True


def test_release_edited_with_previous_snapshot_is_compact():
    p = decide(
        "release",
        {"action": "edited"},
        {"release_edited": {"prev_exists": True, "diff": {"body_changed": True}}},
    )
    assert p.skip is False
    assert p.variant == "compact"
    assert p.announce is False
