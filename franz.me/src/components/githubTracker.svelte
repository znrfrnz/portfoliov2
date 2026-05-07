<script>
  import { onMount } from 'svelte';
  import { Flame, BarChart2 } from 'lucide-svelte';

  let commits = [];
  let contributions = null;
  let loading = true;

  onMount(async () => {
    try {
      const [commitsRes, contribRes] = await Promise.all([
        fetch('http://127.0.0.1:8000/commits'),
        fetch('http://127.0.0.1:8000/contributions')
      ]);
      commits = await commitsRes.json();
      contributions = await contribRes.json();
    } catch (e) {
      console.error('GitHub API error:', e);
    } finally {
      loading = false;
    }
  });

  function timeAgo(dateStr) {
    const diff = Date.now() - new Date(dateStr);
    const days = Math.floor(diff / 86400000);
    if (days === 0) return 'today';
    if (days === 1) return 'yesterday';
    return `${days}d ago`;
  }

  function getColor(count) {
    if (count === 0) return '#ebedf0';
    if (count <= 3) return '#9be9a8';
    if (count <= 6) return '#40c463';
    if (count <= 9) return '#30a14e';
    return '#216e39';
  }

  // group commits by repo
  $: grouped = commits.reduce((acc, c) => {
    if (!acc[c.repo]) acc[c.repo] = [];
    acc[c.repo].push(c);
    return acc;
  }, {});

  // last 16 weeks of contributions (112 days)
  $: recentDays = contributions?.contributions?.slice(-112) ?? [];
</script>

<section class="container section-card activity">
  <h2>GitHub Activity</h2>

  {#if loading}
    <div class="skeleton-list">
      {#each Array(4) as _}
        <div class="skeleton-row"></div>
      {/each}
    </div>
  {:else}

    <!-- Stats row -->
    {#if contributions}
      <div class="stats">
        <div class="stat">
          <BarChart2 class="stat-icon" />
          <span><strong>{contributions.total}</strong> contributions this year</span>
        </div>
        <div class="stat">
          <Flame class="stat-icon" />
          <span><strong>{contributions.current_streak}</strong> day streak</span>
        </div>
      </div>
    {/if}

    <!-- Contribution calendar -->
    {#if recentDays.length}
      <div class="calendar">
        {#each recentDays as day}
          <div
            class="cal-cell"
            style="background:{getColor(day.contributionCount)}"
            title="{day.contributionCount} contributions on {day.date}"
          ></div>
        {/each}
      </div>
    {/if}

    <!-- Timeline feed grouped by repo -->
    <div class="feed">
      {#each Object.entries(grouped) as [repo, repoCommits]}
        <div class="feed-group">
          <div class="feed-repo">
            <svg class="repo-icon" viewBox="0 0 16 16" fill="currentColor">
              <path d="M2 2.5A2.5 2.5 0 0 1 4.5 0h8.75a.75.75 0 0 1 .75.75v12.5a.75.75 0 0 1-.75.75h-2.5a.75.75 0 0 1 0-1.5h1.75v-2h-8a1 1 0 0 0-.714 1.7.75.75 0 1 1-1.072 1.05A2.495 2.495 0 0 1 2 11.5Zm10.5-1h-8a1 1 0 0 0-1 1v6.708A2.486 2.486 0 0 1 4.5 9h8Z"/>
            </svg>
            <a href="https://github.com/znrfrnz/{repo}" target="_blank" rel="noopener noreferrer" class="repo-name">
              znrfrnz/<strong>{repo}</strong>
            </a>
          </div>

          <ul class="commit-list">
            {#each repoCommits as commit}
              <li class="commit-item">
                <div class="commit-dot"></div>
                <div class="commit-body">
                  <a href={commit.url} target="_blank" rel="noopener noreferrer" class="commit-msg">
                    {commit.message}
                  </a>
                  <span class="commit-meta">
                    <code class="sha">{commit.sha}</code>
                    <span class="dot-sep">·</span>
                    {timeAgo(commit.date)}
                  </span>
                </div>
              </li>
            {/each}
          </ul>
        </div>
      {/each}
    </div>
  {/if}
</section>

<style>
  .activity {
    background: var(--surface);
    border-radius: 0.9rem;
    padding: 1.25rem;
    display: grid;
    gap: 1.1rem;
  }

  /* Stats */
  .stats {
    display: flex;
    gap: 1.5rem;
    flex-wrap: wrap;
  }

  .stat {
    display: flex;
    align-items: center;
    gap: 0.4rem;
    font-size: 0.88rem;
    color: var(--muted);
  }

  /* Calendar */
  .calendar {
    display: grid;
    grid-template-columns: repeat(16, 20px);
    grid-template-rows: repeat(7, 20px);
    grid-auto-flow: column;
    gap: 3px;
  }

  .cal-cell {
    aspect-ratio: 1;
    border-radius: 2px;
  }

  /* Feed */
  .feed {
    display: grid;
    gap: 1.2rem;
  }

  .feed-group {
    display: grid;
    gap: 0.5rem;
  }

  .feed-repo {
    display: flex;
    align-items: center;
    gap: 0.4rem;
    font-size: 0.88rem;
  }

  .repo-icon {
    width: 14px;
    height: 14px;
    color: var(--muted);
    flex-shrink: 0;
  }

  .repo-name {
    color: var(--muted);
  }

  .repo-name:hover {
    color: var(--text);
    text-decoration: underline;
  }

  .commit-list {
    list-style: none;
    padding: 0;
    margin: 0;
    border-left: 2px solid #ebedf0;
    margin-left: 6px;
    display: grid;
    gap: 0.45rem;
    padding-left: 1rem;
  }

  .commit-item {
    display: flex;
    align-items: flex-start;
    gap: 0.5rem;
    position: relative;
  }

  .commit-dot {
    position: absolute;
    left: -1.27rem;
    top: 0.35rem;
    width: 8px;
    height: 8px;
    border-radius: 50%;
    background: #fff;
    border: 2px solid #9be9a8;
    flex-shrink: 0;
  }

  .commit-body {
    display: grid;
    gap: 0.1rem;
  }

  .commit-msg {
    font-size: 0.88rem;
    font-weight: 500;
    color: var(--text);
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
    max-width: 36rem;
  }

  .commit-msg:hover {
    text-decoration: underline;
  }

  .commit-meta {
    font-size: 0.75rem;
    color: var(--muted);
    display: flex;
    align-items: center;
    gap: 0.3rem;
  }

  .sha {
    font-family: monospace;
    font-size: 0.75rem;
    background: #f0f0f0;
    padding: 0.05rem 0.3rem;
    border-radius: 3px;
    color: var(--text);
  }

  .dot-sep { color: #ccc; }

  /* Skeleton */
  .skeleton-list { display: grid; gap: 0.6rem; }
  .skeleton-row {
    height: 2.2rem;
    border-radius: 0.4rem;
    background: linear-gradient(90deg, #f0f0f0 25%, #e0e0e0 50%, #f0f0f0 75%);
    background-size: 200% 100%;
    animation: shimmer 1.2s infinite;
  }
  @keyframes shimmer {
    0% { background-position: 200% 0; }
    100% { background-position: -200% 0; }
  }

  :global(.stat-icon) { width: 14px; height: 14px; }
</style>