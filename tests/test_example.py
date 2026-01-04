import pytest
from endpoint_timer import EndpointTimer


@pytest.mark.smoke
def test_endpoint_timer_measures_all_endpoints():
    """Test that endpoint timer can measure all endpoints"""
    timer = EndpointTimer()
    timer.measure_all_endpoints()

    results = timer.get_results()
    assert len(results) == 3
    assert all('duration' in r for r in results)


@pytest.mark.smoke
def test_endpoint_timer_returns_successful_results():
    """Test that endpoints return successful responses"""
    timer = EndpointTimer()
    timer.measure_all_endpoints()

    results = timer.get_results()
    successful = [r for r in results if r['success']]

    # All endpoints should succeed
    assert len(successful) == 3
    assert all(r['status_code'] == 200 for r in successful)


def test_endpoint_timer_sorts_by_duration():
    """Test that results can be sorted by duration"""
    timer = EndpointTimer()
    timer.measure_all_endpoints()

    results = timer.get_results()
    successful = [r for r in results if r['success']]
    sorted_results = sorted(successful, key=lambda x: x['duration'])

    # Verify sorting works
    assert len(sorted_results) > 0
    for i in range(len(sorted_results) - 1):
        assert sorted_results[i]['duration'] <= sorted_results[i + 1]['duration']
