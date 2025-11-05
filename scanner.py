#!/usr/bin/env python3
"""
Network Scanner CLI - Nmap + CSV + Rich
Desenvolvido para segurança e auditoria de redes. by infr4Sec
"""
import argparse
import nmap
import pandas as pd
from datetime import datetime
from rich.console import Console
from rich.table import Table
from rich import box
import os
import sys

# Configurações
REPORT_DIR = "reports"
os.makedirs(REPORT_DIR, exist_ok=True)

console = Console()

def parse_ports(port_str):
    """Converte '22,80,443' → [22, 80, 443]"""
    try:
        return [int(p.strip()) for p in port_str.split(',') if p.strip().isdigit()]
    except:
        console.print("[red]Erro: portas devem ser números separados por vírgula.[/]")
        sys.exit(1)

def scan_network(ip_range, ports):
    """Executa varredura com Nmap"""
    console.print(f"[bold blue]Iniciando varredura em {ip_range}...[/]")
    console.print(f"[dim]Portas alvo: {', '.join(map(str, ports))}[/]")

    nm = nmap.PortScanner()
    results = []

    # Scan de hosts + portas
    try:
        nm.scan(hosts=ip_range, arguments=f"-p {','.join(map(str, ports))} -T4 --open")
    except Exception as e:
        console.print(f"[red]Erro no Nmap: {e}[/]")
        sys.exit(1)

    hosts_up = 0
    for host in nm.all_hosts():
        if nm[host].state() == 'up':
            hosts_up += 1
            for proto in nm[host].all_protocols():
                ports_open = nm[host][proto].keys()
                for port in ports:
                    status = "Aberta" if port in ports_open else "Fechada"
                    service = nm[host][proto][port].get('name', 'desconhecido') if status == "Aberta" else ""
                    results.append({
                        "IP": host,
                        "Porta": port,
                        "Serviço": service,
                        "Status": status,
                        "Timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    })

    console.print(f"[green]Hosts ativos encontrados: {hosts_up}[/]")
    return results

def display_results(results):
    """Exibe tabela colorida no terminal"""
    if not results:
        console.print("[yellow]Nenhum host ou porta encontrada.[/]")
        return

    table = Table(title="Resultados da Varredura", box=box.ROUNDED, show_header=True)
    table.add_column("IP", style="cyan")
    table.add_column("Porta", justify="center")
    table.add_column("Serviço", style="magenta")
    table.add_column("Status", justify="center")

    for row in results:
        status_color = "green" if row["Status"] == "Aberta" else "red"
        table.add_row(
            row["IP"],
            str(row["Porta"]),
            row["Serviço"],
            f"[{status_color}]{row['Status']}[/]"
        )

    console.print(table)

def save_csv(results, output_file=None):
    """Salva resultados em CSV"""
    if not results:
        return None

    df = pd.DataFrame(results)
    timestamp = datetime.now().strftime("%Y-%m-%d_%H%M%S")
    filename = output_file or f"{REPORT_DIR}/scan_{timestamp}.csv"
    df.to_csv(filename, index=False, encoding='utf-8')
    return filename

def main():
    parser = argparse.ArgumentParser(
        description="Network Scanner CLI - Nmap + CSV + Rich",
        formatter_class=argparse.RawTextHelpFormatter
    )
    parser.add_argument("--range", required=True, help="Range de IPs (ex: 192.168.0.0/24)")
    parser.add_argument("--ports", required=True, help="Portas separadas por vírgula (ex: 22,80,443)")
    parser.add_argument("--output", help="Nome do arquivo CSV de saída")

    args = parser.parse_args()

    ports = parse_ports(args.ports)
    results = scan_network(args.range, ports)
    display_results(results)
    
    if results:
        csv_file = save_csv(results, args.output)
        console.print(f"\n[bold green]Relatório salvo em:[/] {csv_file}")
    else:
        console.print("\n[yellow]Nenhum dado para salvar.[/]")

if __name__ == "__main__":
    # Verifica se Nmap está no PATH
    import shutil
    if not shutil.which("nmap"):
        console.print("[bold red]ERRO: Nmap não encontrado! Instale com 'sudo apt install nmap'[/]")
        sys.exit(1)
    main()