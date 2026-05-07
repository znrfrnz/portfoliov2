<script context="module">
	import { Mail } from 'lucide-svelte';
    import { MapPin } from 'lucide-svelte';
	import GitHub from './githubTracker.svelte';

    export const recentProjects = [
        {title: 'Binty', 
        description: 'Filipino-first wellness companion',
		link: 'https://github.com/Badoobi/binty'
        },
        {title: 'Meowmalize', 
        description: 'Information management study tool',
        link: 'meowmalize-production.up.railway.app'},
        {title: 'ARK PH', 
        description: 'Game development organization website',
        link: 'arkph.tech'},
        {title: 'BSIT 2-1 Valentines wall', 
        description: 'Valentines post-it wall with Spotify and Supabase integration',
        link: 'https://2-1-valentines.vercel.app'},
    ];
</script>

<main class="page">

    <!-- profile header -->
	<section class="container section-card profile-header">
		<img class="profile" src="/profile.svg" alt="Profile Picture" />
		<div class="profile-info">
			<h1 class="home-name">Franz Emmanuel F. Baes</h1>
			<h2 class="home-location"><MapPin class="map-pin-icon"/>Manila, Philippines</h2>
			<h2 class="home-title">2nd year BSIT Student</h2>
			<div class="profile-btns">
				<button class="profile-header-btn">
					<Mail class="mail-icon"/>Send an Email
				</button>
			</div>
		</div>
	</section>
    <!-- about section -->
	<section class="container section-card profile-about">
		<h2>About</h2>
		<p class="about">
			Hello! I am a 2nd year BSIT student from
			<a class="PUP" href="https://www.pup.edu.ph">Polytechnic University of the Philippines</a>.
			Joining hackathons with friends and developing solutions to real-world problems are some of my passions.
			I seek happiness in life and strive to make a positive impact on those around me.
		</p>
	</section>

	<section class="container section-card tech-stack">
        <div class="tech-stack-header">
            <h2>Tech Stack</h2>
            <!-- <button class="view-all">View All ></button> -->
        </div>
		<h4 class="stack-title">Frontend</h4>
		<ul class="stack-list">
			<li>JavaScript</li>
			<li>React</li>
			<li>Next.js</li>
			<li>Svelte</li>
		</ul>
		<h4 class="stack-title">Backend</h4>
		<ul class="stack-list">
			<li>Node.js</li>
			<li>Python</li>
		</ul>
		<h4 class="stack-title">Developer Tools</h4>
		<ul class="stack-list">
			<li>Git</li>
			<li>Docker</li>
		</ul>
	</section>

    <!-- project section -->
    <section class="container section-card project-section">
        <div class="projects-header">
            <h2>Recent Projects</h2>
			<a
				href="/projects">
            <button class="view-all">View All ></button>
			</a>
        </div>
        
        <div class="project-grid">
            {#each recentProjects as project}
            <a 
                href={project.link}
                target="_blank"
                rel="noopener noreferrer"
                class="project-card">
                <h4>{project.title}</h4>
                <p>{project.description}</p>
             </a>
            {/each}
        </div>
    </section>

	<GitHub></GitHub>
</main>

<style>
	.section-card {
		background: var(--surface);
		border: 0px solid transparent;
		border-radius: 0.9rem;
		padding: 1.25rem;
	}

	/* profile header */
	.profile-header {
		display: flex;
		align-items: center;
		gap: 1.25rem;
	}

	.profile-info {
		display: grid;
		gap: 0.3rem;
	}

	.profile {
		width: 200px;
		height: 200px;
		border-radius: 0.75rem;
		object-fit: cover;
	}

	.home-name {
		margin: 0;
        white-space: nowrap;
	}

	.home-title {
		margin-top: 0.35rem;
		font-size: 20px;
	}

	.profile-btns {
		display: flex;
		gap: 0.6rem;
		margin-top: 0.65rem;
	}

	.profile-header-btn {
		display: inline-flex;
		align-items: center;
		border: 1px solid var(--accent);
        border-radius: 0rem;
        border-color: black;
		font-weight: bold;
		padding: 0.5rem 0.8rem;
        cursor: pointer;
	}

	/* about section */
	.about {
		padding-top: 0.7rem;
		text-align: justify;
		line-height: 1.6;
	}

	/* tech stack section */
	.tech-stack h4 {
		margin-top: 1rem;
        margin-bottom: 0.4rem;
	}

    .tech-stack-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        gap: 1rem;
    }

	.stack-list {
		list-style: none;
		padding: 0;
		margin: 0.45rem 0 0;
		display: flex;
		flex-wrap: wrap;
		gap: 0.4rem;
	}

	.stack-list li {
		padding-inline: 0.5rem;
		background:white;
		border: 0px solid transparent;
	}

    .view-all {
        border: 1px solid transparent;
        font-weight: bold;
        cursor: pointer;
		background: white;
		padding: 0.42rem 0.75rem;
    }

	/* icons */
    :global(.mail-icon) {
        width: 15px;
        height: 15px;
        vertical-align: middle;
        margin-bottom: 1px;
        margin-right: 5px;
    }
    :global(.map-pin-icon) {
        width: 20px;
        vertical-align: middle;
        margin-bottom: 1px;
        margin-right: 5px;
        color: var(--accent);
    }

    /* project section */
    .projects-header {
        margin-bottom: 1rem;
        display: flex;
        justify-content: space-between;
        align-items: center;
    }

    .project-grid {
        display: grid;
        gap: 1rem;
        grid-template-columns: repeat(2, minmax(14rem, 1fr));
    }

    .project-card h4 {
        margin: 0;
    }

    .project-card {
        display: grid;
        padding: 0.5rem;
        cursor: pointer;
        transition: transform 0.18s ease, box-shadow 0.18s ease;
    }

    .project-card:hover {
        transform: translateY(-3px);
    }

    .project-card:active {
        transform: translateY(-1px);
    }

	@media (max-width: 720px) {
		.profile-header {
			flex-direction: column;
			align-items: flex-start;
		}

		.profile {
			width: 150px;
			height: 150px;
		}

		.tech-stack-header {
			flex-wrap: wrap
		}

        .project-grid {
        grid-template-columns: repeat(2, 1fr);
    }
	}

</style>
