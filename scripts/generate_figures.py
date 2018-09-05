"""Generate figures for 712 results."""


# Configure matplotlib
import matplotlib; matplotlib.use('agg')  # noqa


# Imports
from datetime import timedelta
from matplotlib import pyplot as plt
from pathlib import Path
import math
import matplotlib
import pandas
import re
import seaborn as sns


# Project paths and file names
PROJECT_ROOT = Path(__file__).parent.parent
FIGURES_DIR = PROJECT_ROOT / 'report/figures'
DATA_DIR = PROJECT_ROOT / 'data'
STATS_FILE_NAME = 'build_stats.csv'
FAILING_FILE_NAME = 'failing_tests.csv'
FLAKY_FILE_NAME = 'flaky_tests.csv'
METADATA_FILE_NAME = 'metadata.csv'


# Pandas column names
ID = 'id'
TIME = 'time'
EXECUTION = 'execution'
CLASSNAME = 'classname'
NAME = 'name'
NUM_FAILING = 'num_failing'
DRIVER = 'driver'
WAIT = 'wait'
PROCESSOR_TYPE = 'processor_type'
PROCESSOR_CORES = 'processor_cores'
PROCESSOR_CLOCKRATE_GHZ = 'processor_clockrate_ghz'
MEMORY_GB = 'memory_gb'
OS = 'os'
COUNT = 'count'
MEMORY = 'memory'
SYSTEM = 'system'
METADATA_COLUMNS = [DRIVER, WAIT, PROCESSOR_TYPE, PROCESSOR_CORES, PROCESSOR_CLOCKRATE_GHZ, MEMORY_GB, OS]
STATS_COLUMNS = [ID, TIME, DRIVER, WAIT]
FAILING_COLUMNS = [DRIVER, WAIT, EXECUTION, CLASSNAME, NAME, TIME]
FLAKY_COLUMNS = [DRIVER, WAIT, CLASSNAME, NAME, NUM_FAILING]

# Evaluation driver and wait names
CHROME = 'chrome'
CHROME_NO_RESTART_8GB = 'chrome_no_restart_8gb'
CHROME_NO_RESTART_NETBOOK = 'chrome_no_restart_netbook'
FIREFOX = 'firefox'
HTMLUNIT = 'htmlunit'
MAIN_DRIVERS = [CHROME, HTMLUNIT]
NETBOOK_ANGULAR = 'angular'
NETBOOK_EXPLICIT = 'explicit'
NETBOOK_IMPLICIT = 'implicit'
NETBOOK_THREAD = 'thread'
NETBOOK_EVALUTATIONS = [NETBOOK_ANGULAR, NETBOOK_EXPLICIT, NETBOOK_IMPLICIT, NETBOOK_THREAD]
LINUX_2GB_ANGULAR = 'angular_2gb'
LINUX_4GB_ANGULAR = 'angular_4gb'
LINUX_8GB_ANGULAR = 'angular_8gb'
LINUX_16GB_ANGULAR = 'angular_16gb'
LINUX_2GB_EXPLICIT = 'explicit_2gb'
LINUX_4GB_EXPLICIT = 'explicit_4gb'
LINUX_8GB_EXPLICIT = 'explicit_8gb'
LINUX_16GB_EXPLICIT = 'explicit_16gb'
WINDOWS_8GB_ANGULAR = 'angular_8gb_win_hp'
WINDOWS_ANGULAR_NOWAIT = 'angular_windows'
LINUX_ANGULAR_NOWAIT = 'angular_linux'
NETBOOK_ANGULAR_NOWAIT = 'angular_netbook'
LINUX_MEMORY_EVALUATIONS = [
    LINUX_2GB_ANGULAR, LINUX_4GB_ANGULAR, LINUX_8GB_ANGULAR, LINUX_16GB_ANGULAR,
    LINUX_2GB_EXPLICIT, LINUX_4GB_EXPLICIT, LINUX_8GB_EXPLICIT, LINUX_16GB_EXPLICIT
]
WINDOWS_4090K_ANGULAR = 'angular_4090k'
WINDOWS_4090K_EXPLICIT = 'explicit_4090k'


def _get_build_duration(duration_str):
    try:
        hours, minutes, seconds = map(float, duration_str.split(':'))
        return timedelta(hours=hours, minutes=minutes, seconds=seconds).seconds
    except ValueError:
        return -1


def read_results():
    """Read all results from the data dir."""

    # Get all pairs of (driver, wait) directories in data/
    results = map(lambda p: p.parts[-2:], DATA_DIR.glob('*/*/'))

    # Initialize a dataframe for build stats, failing tests, and flaky tests
    metadata = pandas.DataFrame([], columns=METADATA_COLUMNS)
    build_stats = pandas.DataFrame([], columns=STATS_COLUMNS)
    failing_tests = pandas.DataFrame([], columns=FAILING_COLUMNS)
    flaky_tests = pandas.DataFrame([], columns=FLAKY_COLUMNS)

    # Iterate over all results
    for driver, wait in results:

        # Compute wait dir
        wait_dir = DATA_DIR / driver / wait

        # Load metadata
        metadata_path = wait_dir / METADATA_FILE_NAME
        if metadata_path.exists():
            df = pandas.read_csv(metadata_path)
            df[DRIVER] = driver
            df[WAIT] = wait
            metadata = pandas.concat([metadata, df], ignore_index=True)

        # Load build stats
        stats_path = wait_dir / STATS_FILE_NAME
        if stats_path.exists():
            df = pandas.read_csv(stats_path)
            df[DRIVER] = driver
            df[WAIT] = wait
            build_stats = pandas.concat([build_stats, df], ignore_index=True)

        # Load failing tests
        failing_path = wait_dir / FAILING_FILE_NAME
        if failing_path.exists():
            df = pandas.read_csv(failing_path)
            df[DRIVER] = driver
            df[WAIT] = wait
            failing_tests = pandas.concat([failing_tests, df], ignore_index=True)

        # Load flaky tests
        flaky_path = wait_dir / FLAKY_FILE_NAME
        if flaky_path.exists():
            df = pandas.read_csv(flaky_path)
            df[DRIVER] = driver
            df[WAIT] = wait
            flaky_tests = pandas.concat([flaky_tests, df], ignore_index=True)

    # Parse build time as seconds
    build_stats[TIME] = build_stats[TIME].map(_get_build_duration)

    # Return all results
    return metadata, build_stats, failing_tests, flaky_tests


def generate_flakiness_heatmap(flaky_tests):
    """Given flaky test results, generate a driver/wait heatmap."""

    # Aggregate based on driver and wait
    agg = flaky_tests.groupby([DRIVER, WAIT]).count()[[CLASSNAME]].rename(columns={CLASSNAME: 'count'}).unstack()

    # Drop the top level from the column multi index.
    agg.columns = agg.columns.droplevel()

    # Create figure
    fig = plt.figure()
    sns.heatmap(agg, mask=agg.isnull())
    plt.tight_layout()
    fig.savefig(FIGURES_DIR / 'map.pdf')
    plt.close()


def chrome_vs_htmlunit_flakiness(flaky_tests):
    """Print the number of flaky tests for Chrome and HtmlUnit.

    We have all this data for evaluations on the netbook. Netbook
    evaluations are the ones without an _X suffix, so we subset to
    only these.
    """

    # Subset to the data that was run on the netbook
    netbook_subset = flaky_tests[
        flaky_tests[DRIVER].isin(MAIN_DRIVERS)
        &
        flaky_tests[WAIT].isin(NETBOOK_EVALUTATIONS)
    ].copy()

    # Rename implicit => no wait
    netbook_subset.loc[netbook_subset[WAIT] == 'implicit', WAIT] = 'no wait'

    # Now group by driver and wait so that we can count the number of flaky tests for each combination
    # Also create a count column and drop the others for convenience
    x_label = 'Wait Strategy'
    y_label = 'Number of Flaky Tests'
    hue_label = 'Driver'
    count = netbook_subset.groupby([DRIVER, WAIT], as_index=False).count()
    count = count.drop(columns=[NAME, NUM_FAILING]).rename(columns={
        WAIT: x_label,
        CLASSNAME: y_label,
        DRIVER: hue_label
    })

    # Now make this a bar plot thing
    fig = plt.figure()
    ax = sns.barplot(x=x_label, y=y_label, hue=hue_label, data=count, palette='muted')

    # Get all rectangles in the bar plot axis and sort them by increasing (x, y) value
    rectangles = sorted(
        [r for r in ax.get_children() if type(r) == matplotlib.patches.Rectangle],
        key=lambda r: (r.get_x(), r.get_y())
    )

    # All the rectangles are the same width, so just calculate the width of the first one
    # Calculate some reasonable padding for the far left and right
    width = rectangles[0].get_width()
    padding = width / 2

    # Move the first bar up by its width to be in the empty spot
    rectangles[0].set_x(rectangles[0].get_x() + width)

    # Reset the axis limits because the bar moved. Include padding.
    ax.set_xlim(rectangles[0].get_x() - padding, rectangles[-1].get_x() + width + padding)

    # Get the old x axis tick/label positions
    # Create new ticks with the zeroth moved up by half the width of the bar
    # Set new tick label positions
    old_ticks = ax.get_xticks()
    new_ticks = [old_ticks[0] + width / 2, *old_ticks[1:]]
    ax.set_xticks(new_ticks)

    # Do layout things and save
    plt.tight_layout()
    fig.savefig(FIGURES_DIR / 'chrome_vs_htmlunit_flakiness.pdf')

    # Remember to close the plot
    plt.close()


def failures_by_memory_level(failing_tests):
    """Plot the number of flaky tests by memory level."""

    # Subset to only HtmlUnit and Chrome using explicit and angular
    # waits on our linux system
    linux_subset = failing_tests[
        failing_tests[DRIVER].isin(MAIN_DRIVERS)
        &
        failing_tests[WAIT].isin(LINUX_MEMORY_EVALUATIONS)
        ]

    # Group by driver and wait and get a count of the number of tests
    linux_subset = linux_subset.groupby([DRIVER, WAIT], as_index=False).count()

    # Now, add a memory column by splitting off the memory in the wait name
    linux_subset[MEMORY] = linux_subset[WAIT].apply(lambda v: int(re.match(r'[a-zA-Z]+_([0-9]+)gb', v).group(1)))

    # Next, normalize ethe wait names by removing the suffix
    linux_subset[WAIT] = linux_subset[WAIT].map(lambda v: re.match(r'([a-zA-Z]+)', v).group(1))

    # Finally, drop name and num_failing, convert the classname to a count column, and
    # then relabel appropriately
    linux_subset = linux_subset.drop(columns=[EXECUTION, NAME, TIME])
    linux_subset = linux_subset.rename(columns={
        CLASSNAME: COUNT
    })

    # Now, group by driver and wait again
    groups = linux_subset.groupby([DRIVER, WAIT])

    # Start a new figure
    fig = plt.figure()

    # Now, iterate over each group. These are sets of data points for each line.
    legend = []
    for idx, group in groups:

        # Get all point pairs in this group. A pair is defined as the
        # (x, y) coordinate, where x is the log scaled memory value
        # and y is the count of flaky tests. Then sort them by increasing
        # memory value
        x, y = zip(*sorted(zip(
            group[MEMORY].map(lambda v: int(math.log(v, 2))),
            group[COUNT]
        )))

        # Plot and add to legend
        lines = plt.plot(x, y, marker='o', markersize=10, linewidth=3)
        legend.append(matplotlib.patches.Patch(
            color=lines[0].get_color(),
            label='{} + {}'.format(*idx)
        ))

    # Now get the figure axes and set xtick positions and labels
    ax = fig.get_axes()[0]
    ax.set_xticks(list(range(1, 5)))
    ax.set_xticklabels([2 ** m for m in range(1, 5)])

    # Set x and y labels
    ax.set_xlabel('Memory (GB)')
    ax.set_ylabel('Number of Test Failures')

    # Add a nifty legend
    ax.legend(handles=legend)

    # Do layout and save
    plt.tight_layout()
    plt.savefig(FIGURES_DIR / 'failures_by_memory_level.pdf')

    # Remember to close the plot
    plt.close()


def netbook_vs_hp_flakiness(flaky_tests):
    """Plot the number of flaky tests in netbook vs HP-Linux evaluations."""

    # Subset to netbook and HP-Linux flaky tests for Chrome and HtmlUnit
    subset = flaky_tests[
        flaky_tests[DRIVER].isin(MAIN_DRIVERS)
        &
        flaky_tests[WAIT].isin([LINUX_4GB_ANGULAR, LINUX_4GB_EXPLICIT, NETBOOK_EXPLICIT, NETBOOK_ANGULAR])
    ]

    # Group by driver and wait strategy
    count = subset.groupby([DRIVER, WAIT], as_index=False).count().drop(columns=[NAME, NUM_FAILING])

    # Determine which system each data point is from
    count[SYSTEM] = count[WAIT].apply(lambda v: 'HP-Linux' if '_4gb' in v else 'NB-Linux')

    # Now normalize the wait name
    count[WAIT] = count[WAIT].map(lambda v: re.match(r'([a-zA-Z]+)', v).group(1))

    # Combine the driver and wait
    count[DRIVER] = count[DRIVER] + ' + ' + count[WAIT]
    count = count.drop(columns=[WAIT])

    # Give columns reasonable names to be used in the chart
    x_label = 'Driver'
    y_label = 'Number of Flaky Tests'
    hue_label = 'System'
    count = count.rename(columns={
        DRIVER: x_label,
        CLASSNAME: y_label,
        SYSTEM: hue_label
    })

    # Now make this a bar plot thing
    fig = plt.figure()
    sns.barplot(x=x_label, y=y_label, hue=hue_label, data=count, palette='muted')

    # Do layout things and save
    plt.tight_layout()
    fig.savefig(FIGURES_DIR / 'netbook_vs_hp_flakiness.pdf')

    # Remember to close the plot
    plt.close()


def restart_vs_no_build_time(build_stats):
    """Plot distribution for build performance with restarts and no restarts."""

    # Subset to HP-Linux, HP-Windows, and Netbook chrome + angular builds
    # With restarts and no restarts. Also filter to those with a positive
    # Time (exclude errors)
    waits = [
        NETBOOK_ANGULAR, NETBOOK_ANGULAR_NOWAIT,
        LINUX_8GB_ANGULAR,  LINUX_ANGULAR_NOWAIT,
        WINDOWS_8GB_ANGULAR, WINDOWS_ANGULAR_NOWAIT
    ]
    build_stats = build_stats[
        build_stats[DRIVER].isin([CHROME, CHROME_NO_RESTART_8GB, CHROME_NO_RESTART_NETBOOK])
        &
        build_stats[WAIT].isin(waits)
        &
        (build_stats[TIME] >= 0)
    ].copy()

    def _map_system(wait):
        if wait in [NETBOOK_ANGULAR_NOWAIT, NETBOOK_ANGULAR]:
            return 'NB-Linux'
        if wait in [LINUX_ANGULAR_NOWAIT, LINUX_8GB_ANGULAR]:
            return 'HP-Linux'
        if wait in [WINDOWS_ANGULAR_NOWAIT, WINDOWS_8GB_ANGULAR]:
            return 'HP-Windows'

    def _map_restarts(wait):
        if wait in [NETBOOK_ANGULAR_NOWAIT, LINUX_ANGULAR_NOWAIT, WINDOWS_ANGULAR_NOWAIT]:
            return 'Without Restart'
        else:
            return 'With Restart'

    # Add system column
    restart = 'Restart'
    build_stats[SYSTEM] = build_stats[WAIT].apply(_map_system)
    build_stats[restart] = build_stats[WAIT].apply(_map_restarts)

    # Drop unused id column
    build_stats = build_stats.drop(columns=[ID, DRIVER, WAIT])

    # Compute mean time
    mean = build_stats.groupby([SYSTEM, restart], as_index=False).agg({TIME: 'mean'})

    # Rename columns
    x_label = 'System'
    y_label = 'Average Build Time (Seconds)'
    mean = mean.rename(columns={
        SYSTEM: x_label,
        TIME: y_label
    })

    # Start figure
    fig = plt.figure()

    # Draw boxplot
    sns.barplot(
        x=x_label,
        y=y_label,
        hue=restart,
        hue_order=['With Restart', 'Without Restart'],
        order=['NB-Linux', 'HP-Windows', 'HP-Linux'],
        data=mean,
        palette='muted'
    )

    # Set layout and save
    plt.tight_layout()
    fig.savefig(FIGURES_DIR / 'restart_vs_no_build_time.pdf')

    # Close plot
    plt.close()


def main():
    """Generate figures."""

    # Make sure figures directory exists
    FIGURES_DIR.mkdir(exist_ok=True)

    # Read results
    metadata, build_stats, failing_tests, flaky_tests = read_results()

    # Generate figures
    # generate_flakiness_heatmap(flaky_tests)
    chrome_vs_htmlunit_flakiness(flaky_tests)
    failures_by_memory_level(failing_tests)
    netbook_vs_hp_flakiness(flaky_tests)
    restart_vs_no_build_time(build_stats)

    # With print context
    context = pandas.option_context(
        'display.max_rows', None,
        'display.max_columns', None,
        'display.max_colwidth', 70,
        'expand_frame_repr', False,
        'justify', 'right'
    )
    with context:

        # Experiment metadata
        print('Experiment metadata:\n{}'.format(metadata[METADATA_COLUMNS]))

        # Get flaky tests groups fro (driver, wait) combinations
        flaky_groups = flaky_tests[[DRIVER, WAIT, NUM_FAILING]].groupby([DRIVER, WAIT])

        def _normalize_missing_values(s):
            """Helper method for normalizing execution values.

            If some execution was never run, e.g. (htmlunit, angular), the correct
            output is NaN, or some other value which identifies the experiment was
            never run. However, if an experiment was run and no flaky tests were
            found, the correct value should be 0. This method normalizes NaN values
            reported by groupby because it has no knowledge of if something was not
            run or if it was and no results are present. We take advantage of the
            available execution metadata to tell if some experiment was run or not.
            """
            wait = s.name[1]
            for driver in s.index:
                has_metadata = ((metadata['driver'] == driver) & (metadata['wait'] == wait)).any()
                if has_metadata and math.isnan(s[driver]):
                    s[driver] = 0
            return s

        # Statistics about the total number of failing and flaky
        print('Total number of flaky tests:\n{}'.format(
            flaky_groups.count().unstack().apply(_normalize_missing_values)
        ))
        print('Number of flaky test failures:\n{}'.format(
            flaky_groups.sum().unstack().apply(_normalize_missing_values)
        ))
        print('Total number of test failures:\n{}'.format(
            failing_tests.groupby([DRIVER, WAIT]).count()[[CLASSNAME]].unstack()
        ))


# Invoke main
if __name__ == '__main__':
    main()
