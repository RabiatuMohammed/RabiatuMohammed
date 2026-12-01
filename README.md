![Detection Engineering](banner.png)

<p align="center">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&size=20&duration=3500&pause=1200&color=22D3EE&center=true&vCenter=true&width=640&lines=I+test+whether+Sentinel+detections+actually+fire;Every+detection+here+has+a+date+it+last+worked;Contained+a+lab+PHI+exfiltration+in+55+minutes;Open+to+detection+engineering+roles+and+contract+work" alt="I test whether Sentinel detections actually fire" />
</p>

<p align="center">
  <a href="https://www.linkedin.com/in/rabiatu-mohammed-azure/"><img src="https://img.shields.io/badge/LinkedIn-Rabiatu_Mohammed-0A66C2?style=flat-square&logo=linkedin" alt="LinkedIn" /></a>
  <a href="https://rabiatucloud.hashnode.dev"><img src="https://img.shields.io/badge/Blog-Hashnode-2962FF?style=flat-square&logo=hashnode&logoColor=white" alt="Blog" /></a>
  <a href="https://github.com/RabiatuMohammed/sentinel-detections"><img src="https://img.shields.io/badge/Code-sentinel--detections-22D3EE?style=flat-square&logo=github" alt="sentinel-detections" /></a>
</p>

```kql
SecurityEngineers
| where Name == "Rabiatu Mohammed"
| project Role   = "Detection Engineer",
          Stack  = "Microsoft Sentinel, Defender XDR, Entra ID, KQL",
          Focus  = "Fewer, better alerts, and log sources that actually arrive",
          Base   = "Abuja, Nigeria",
          OpenTo = "UK, Ireland, Netherlands, Germany, Luxembourg"
```

Two of my contributions have been reviewed and merged into Microsoft's own [Azure-Sentinel](https://github.com/Azure/Azure-Sentinel) repository: a new hunting query and a MITRE mapping fix.

I came to security from psychology and health care management. I start with what could go wrong for the people involved, then go and look for it in the logs.

> [!NOTE]
> **Working on now:** dating and re-testing every detection in my lab for the evidence ledger below, starting with DET-LEAVER-02.

### My first 30 days on your team

| When | What I'd do | What you'd have |
|---|---|---|
| Week 1 | Check which log sources have gone quiet, and list every analytics rule that depends on them | A list of rules that cannot fire today, and why |
| Weeks 2 to 3 | Test the ten rules that matter most against controlled activity | Which of them actually fire, with the evidence |
| Week 4 | Hand over a dated evidence ledger and the tests behind it | A record the team keeps current, so nobody has to assume |

### How I build a detection

```mermaid
flowchart LR
    A[Threat model<br/>STRIDE + DREAD] --> B[Pseudo-logic<br/>when / and / then / except]
    B --> C{Is the data<br/>arriving?}
    C -- no --> D[Fix the source first]
    D --> C
    C -- yes --> E[Write the KQL]
    E --> F[Test and tune]
    F --> G[Scheduled rule<br/>+ health check]
```

### Evidence ledger

When did each detection last actually fire in my lab? This table ages on its own: a GitHub Action recalculates it every morning from [`ledger.json`](ledger.json).

<!-- LEDGER:START -->
| Detection | Last proven | Age | Status | What happened |
|---|---|---|---|---|
| [DET-PHI-01](https://github.com/RabiatuMohammed/sentinel-detections/tree/main/docs/DET-PHI-01) PHI bulk download from an unfamiliar network | 24 Nov 2026 | 7 days | **Current** | Two live runs: alert, incident and sessions revoked with no manual step |
| [DET-LEAVER-02](https://github.com/RabiatuMohammed/sentinel-detections#catching-the-re-enable-not-just-the-sign-in) Leaver account re-enabled | 01 Nov 2026 | 30 days | **Current** | Fired on the re-enable, two minutes before the test account signed in |

<sub>Updated automatically 01 Dec 2026. Current: proven in the last 30 days. Re-test due: 31 to 90. Stale: over 90.</sub>
<!-- LEDGER:END -->

### Detection log

| When | What | Result |
|---|---|---|
| Dec 2026 | **Accepted by Microsoft:** hunting query for sign-ins after an employee's termination date | Reviewed and merged into Microsoft's [Azure-Sentinel](https://github.com/Azure/Azure-Sentinel/pull/15666) repository. Adapted from INV-03. |
| Nov 2026 | **Accepted by Microsoft:** MITRE T1078.004 added to an existing Sentinel analytics rule | Merged into [Azure-Sentinel](https://github.com/Azure/Azure-Sentinel/pull/15633), rule version 2.1.4 to 2.1.5. |
| Oct 2026 | Leaver account sign-in detection | First version returned 103 rows for one leaver. Now it raises one alert with the sign-ins, apps and IPs in it. |
| Oct 2026 | Data-source health checks | Found 3 of 6 log sources silent for 30 days with no error anywhere. 4 of 10 rules could not fire. |
| Oct 2026 | Silent source rule (DA-02) | Hourly rule with its own allowed silence per table. 0 alerts across 50 simulated runs on current data. |
| Nov 2026 | Leaver account re-enabled (DET-LEAVER-02) | Fired on the re-enable, two minutes before the test account signed in, and showed who re-enabled it. |
| Nov 2026 | Leaver sign-ins since leave date (INV-03) | Hunting query anchored on each person's leave date, after a suggestion from UriShay (CyberSnap). |
| Nov 2026 | PHI bulk download (DET-PHI-01) | First version caught 0 of 4 attacker scenarios in the harness. The rewrite catches all 4, and the playbook revoked the test account's sessions 55 minutes after the download with no manual step. |
| In progress | Binance hack exercise | One detection per attack stage. |

<details>
<summary><b>See the chain: PHI bulk download, detected and contained</b></summary>

<br/>

An attacker with a stolen session pulls patient files out of SharePoint or OneDrive. The rule counts distinct files from addresses the user has never signed in from, and a playbook revokes the sessions on a High alert. Lab run, 24 November 2026 (West Africa Time):

```mermaid
sequenceDiagram
    participant U as Test account (VPN)
    participant S as Sentinel
    participant P as Playbook
    participant E as Entra ID
    U->>S: 06:11 downloads 60 synthetic patient files
    Note over S: 06:21 audit records arrive
    S->>S: 07:06 hourly rule raises High alert
    S->>P: 07:07 automation rule starts playbook
    P->>E: revoke sign-in sessions
    E-->>P: 200, sessions revoked
    Note over U,E: 55 minutes from download to containment
```

Try the rule with the nine test-harness users in your browser: [securescalesystems.com/work/phi-exfiltration](https://www.securescalesystems.com/work/phi-exfiltration). Full write-up, rule, playbook and evidence: [DET-PHI-01](https://github.com/RabiatuMohammed/sentinel-detections/tree/main/detections/DET-PHI-01-phi-bulk-download).

</details>

<details>
<summary><b>See the query: leaver account still signing in</b></summary>

<br/>

Someone has left, but their account wasn't disabled. Their sign-ins look normal, so location rules miss them. This joins sign-ins to HR's leavers list and only counts sign-ins after the leave date.

```kql
let Leavers = Watchlist
    | where TimeGenerated > ago(90d)
    | where WatchlistAlias == "Leavers"
    | summarize arg_max(TimeGenerated, *) by _DTItemId
    | where _DTItemStatus != "Delete"
    | extend RawDate = coalesce(tostring(WatchlistItem["LeaveDate"]), tostring(WatchlistItem[" LeaveDate"]))
    | project UPN = tolower(trim(@"\s", tostring(SearchKey))), LeaveDate = todatetime(trim(@"\s", RawDate));
SigninLogs
| where TimeGenerated > ago(7d)
| where ResultType == "0"
| extend UPN = tolower(UserPrincipalName)
| join kind=inner Leavers on UPN
| where TimeGenerated > LeaveDate
| summarize SignIns = count(), FirstSeen = min(TimeGenerated), LastSeen = max(TimeGenerated),
            Apps = make_set(AppDisplayName), IPs = make_set(IPAddress)
            by UPN, LeaveDate
```

Why `coalesce()` and `trim()`? The CSV had been saved with a space after each comma, so the column was really `" LeaveDate"`. Full notes in [sentinel-detections](https://github.com/RabiatuMohammed/sentinel-detections).

</details>

<details>
<summary><b>See the idea: catching a log source that goes quiet</b></summary>

<br/>

A rule can be switched on and look healthy while the table it reads has stopped receiving data. Nothing errors. DA-02 runs every hour and gives each table its own allowed silence: sign-in logs should never be quiet for a day, but admin logs in a small tenant can be quiet for three.

| Table | Allowed silence |
|---|---|
| AADNonInteractiveUserSignInLogs | 6 hours |
| SigninLogs | 24 hours |
| OfficeActivity | 12 hours |
| AuditLogs | 72 hours |

Full rule: [DA-02-critical-log-source-silent.kql](https://github.com/RabiatuMohammed/sentinel-detections/blob/main/assurance/DA-02-critical-log-source-silent.kql)

</details>

### Break my detection

Think one of my detections misses an attack, or alerts on something harmless? [Open a Break my detection issue](https://github.com/RabiatuMohammed/sentinel-detections/issues/new?template=break-my-detection.yml). If you're right, your scenario goes into the test harness, the rule gets fixed or the gap gets documented, and you get the credit.

### Latest writing

<!-- BLOG-POST-LIST:START -->
- [The leaver who never left: tuning a Sentinel detection from 103 rows to one alert](https://rabiatucloud.hashnode.dev/the-leaver-who-never-left-tuning-a-sentinel-detection-from-103-rows-to-one-alert)
- [How to Set Up Ping URL Tests and Health Checks with Azure Monitor Application Insights.](https://rabiatucloud.hashnode.dev/how-to-set-up-ping-url-tests-and-health-checks-with-azure-monitor-application-insights)
- [Create and Test an ASP.NET Core App in Azure DevOps Pipelines](https://rabiatucloud.hashnode.dev/create-and-test-an-aspnet-core-app-in-azure-devops-pipelines)
<!-- BLOG-POST-LIST:END -->

### Also

- Two IEEE conference papers (2025): MapReduce on IaaS clouds, and DevSecOps refactoring of a legacy app
