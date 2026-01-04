import time
import os
from api_client import APIClient


class EndpointTimer:
    """Measures and reports API endpoint response times"""

    def __init__(self):
        self.client = APIClient()
        self.api_key = os.getenv('API_KEY')
        self.results = []

    def measure_endpoint(self, endpoint, cmd, description):
        """Measure response time for a single endpoint"""
        params = {
            'cmd': cmd,
            'key': self.api_key,
            'json': 'y'
        }

        try:
            start_time = time.time()
            response = self.client.get(endpoint, params=params)
            elapsed_time = time.time() - start_time

            self.results.append({
                'endpoint': endpoint,
                'command': cmd,
                'description': description,
                'duration': elapsed_time,
                'status_code': response.status_code,
                'success': response.status_code == 200
            })

            return elapsed_time
        except Exception as e:
            self.results.append({
                'endpoint': endpoint,
                'command': cmd,
                'description': description,
                'duration': None,
                'status_code': None,
                'success': False,
                'error': str(e)
            })
            return None

    def measure_all_endpoints(self):
        """Measure all configured BART API endpoints"""
        endpoints = [
            ('/bsa.aspx', 'bsa', 'Service Advisories'),
            ('/bsa.aspx', 'count', 'Train Count'),
            ('/bsa.aspx', 'elev', 'Elevator Status'),
        ]

        print("Measuring BART API endpoint response times...\n")

        for endpoint, cmd, description in endpoints:
            duration = self.measure_endpoint(endpoint, cmd, description)
            if duration is not None:
                print(f"{description}: {duration:.3f}s")
            else:
                print(f"{description}: FAILED")

    def print_sorted_results(self):
        """Print results sorted by duration"""
        print("\n" + "=" * 60)
        print("RESULTS SORTED BY RESPONSE TIME")
        print("=" * 60 + "\n")

        # Filter out failed requests and sort by duration
        successful = [r for r in self.results if r['success']]
        sorted_results = sorted(successful, key=lambda x: x['duration'])

        for result in sorted_results:
            print(f"{result['description']:30} {result['duration']:.3f}s")

        # Print failed requests if any
        failed = [r for r in self.results if not r['success']]
        if failed:
            print("\n" + "-" * 60)
            print("FAILED REQUESTS")
            print("-" * 60 + "\n")
            for result in failed:
                error = result.get('error', 'Unknown error')
                print(f"{result['description']:30} {error}")

    def get_results(self):
        """Return the results list"""
        return self.results


def main():
    timer = EndpointTimer()
    timer.measure_all_endpoints()
    timer.print_sorted_results()


if __name__ == '__main__':
    main()
