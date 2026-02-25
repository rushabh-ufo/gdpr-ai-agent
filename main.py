from tools.s3_scanner import scan_s3_buckets
from evaluator.compliance_evaluator import evaluate_s3_compliance
from report.report_generator import generate_compliance_report
from rich import print

def main():
    print("[bold blue]Scanning S3 buckets...[/bold blue]")
    scan_results = scan_s3_buckets()

    print("[bold yellow]Evaluating compliance...[/bold yellow]")
    findings = evaluate_s3_compliance(scan_results)

    print("[bold red]Generating AI Report...[/bold red]")
    report = generate_compliance_report(findings)

    print("\n[bold green]=== GDPR Compliance Report ===[/bold green]")
    print(report)

if __name__ == "__main__":
    main()