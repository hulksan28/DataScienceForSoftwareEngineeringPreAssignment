from pydriller import Repository

repo_url = "https://github.com/apache/jclouds.git"

issue_ids = ['JCLOUDS-27', 'JCLOUDS-43', 'JCLOUDS-276', 'JCLOUDS-435', 'JCLOUDS-1548']
issue_ids = [i.upper() for i in issue_ids]   # case-insensitive matching

total_commits = 0
total_files_changed = 0
total_dmm = 0

for commit in Repository(repo_url).traverse_commits():

    message = commit.msg.upper()

    # check if commit references any issue ID
    if any(issue in message for issue in issue_ids):

        total_commits += 1
        total_files_changed += len(commit.modified_files)

        size = commit.dmm_unit_size or 0
        complexity = commit.dmm_unit_complexity or 0
        interfacing = commit.dmm_unit_interfacing or 0

        total_dmm += size + complexity + interfacing


avg_files_changed = total_files_changed / total_commits
avg_dmm_metric = total_dmm / total_commits


print("Total commits analyzed:", total_commits)
print("Average Number of Files Changed:", avg_files_changed)
print("Average DMM Metric:", avg_dmm_metric)