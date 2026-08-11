# Complexity to refuse (and what to do instead)

For each: what it's actually for, why this project isn't that, the substitute. Two sentences to them, then move on. Never make them feel stupid for asking — these words are everywhere online, aimed at companies 1000x their size.

| They ask for | Actually for | Say instead |
|---|---|---|
| Microservices | Hundreds of engineers who can't ship without tripping over each other | One app, one folder. You are one person; splitting it just means more places to break. |
| Kubernetes / Docker Swarm | Fleets of servers that must survive machines dying | Managed hosting. You'd spend your whole project learning the server, not building the thing. |
| Their own login system | Nothing, basically | Provider login (Supabase/Auth0/Google). Rolling your own means one bug leaks every password permanently. |
| Redis / caching layer | Traffic so heavy the database can't keep up | Nothing yet. With 20 users your database is bored. Add caching the day something is measurably slow. |
| GraphQL | Many client apps with wildly different data needs | Plain REST or the database client directly. Fewer moving parts to learn. |
| A "scalable architecture" for 10,000 users | Products that already have 10,000 users | Build for 20. The rewrite you fear is cheaper than the year you'd lose preparing for users who may never arrive. |
| Message queue / Kafka | Millions of events that cannot be lost | Do the work right away, or a scheduled job every few minutes. |
| Their own VPS to save money | Teams with an ops person | Managed hosting free tier. A self-run server is a second job: updates, backups, break-ins. |
| Native iOS + Android apps | Products needing camera, offline, push at scale | A website that works well on phones. Ship in days, no app store review, one codebase. |
| Multi-tenant / white-label from day one | Selling to many companies | One instance for one group. Add tenancy when a second paying customer exists. |
| AI in the product because it should have AI | Cases where the AI is the value | Ask what job the AI does. If you can't name it, skip it — it costs money per use and can be wrong. |
| Rewriting because a "better" framework exists | Almost never | Finish what works. New framework = relearning everything, same features. |
| Blockchain / crypto storage | Trustless multi-party ledgers | A normal database. Yours has no untrusted parties. |
| A full test suite before anything works | Long-lived code with many contributors | Tests on the money/data-loss paths only. Click-testing the rest is honest at this size. |
| Load testing, CDN tuning, autoscaling | Traffic spikes | Skip. Revisit if a real slowdown appears and you can point at it. |

## Also refuse, quietly

- **Feature creep at intake.** Park extras in a `NOT DOING FOR NOW` list where they can see them; that list is what makes finishing possible.
- **Perfect design before first use.** Ugly and working teaches you more than beautiful and imaginary.
- **Building the admin panel first.** The database dashboard is already an admin panel.
- **Custom charts/dashboards nobody asked for.**
- **Choosing a stack by what's trending.** Pick what has the most answers online for a beginner who gets stuck at 11pm.

## Two things never to talk them out of

Backups, and keeping secrets out of the code. Both are cheap now and unrecoverable later.

## When they push back after you've explained

State the tradeoff once in plain words, then build what they asked for. It's their project. Note the assumption you're now carrying so it's visible later.
