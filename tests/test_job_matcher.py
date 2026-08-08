from job_matcher import JobMatcher


def test_matcher():

    matcher = JobMatcher()

    result = matcher.match_job(
        "Python developer with SQL experience"
    )

    assert "top_matches" in result


def test_top_10():

    matcher = JobMatcher()

    result = matcher.match_job(
        "Python developer"
    )

    assert len(
        result["top_matches"]
    ) <= 10