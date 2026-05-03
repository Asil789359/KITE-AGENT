#!/usr/bin/env python3
"""
Multi-Broker Trading Agent CLI
"""
import click
import yaml
from dotenv import load_dotenv
from src.agent import TradingAgent

load_dotenv()

@click.group()
@click.option('--config', default='config.yaml', help='Config file')
@click.pass_context
def cli(ctx, config):
    with open(config) as f:
        ctx.obj = {'config': yaml.safe_load(f)}

@cli.command()
@click.argument('broker')
@click.pass_context
def login(ctx, broker):
    agent = TradingAgent(broker, ctx.obj['config'])
    agent.login()
    click.echo(f'{broker.capitalize()} logged in.')

@cli.command()
@click.argument('broker')
@click.pass_context
def portfolio(ctx, broker):
    agent = TradingAgent(broker, ctx.obj['config'])
    positions = agent.get_positions()
    click.echo(positions)

@cli.command()
@click.argument('broker')
@click.argument('symbol')
@click.argument('qty', type=int)
@click.option('--side', default='buy')
@click.option('--order-type', default='market')
@click.pass_context
def trade(ctx, broker, symbol, qty, side, order_type):
    agent = TradingAgent(broker, ctx.obj['config'])
    order = agent.place_order(side, symbol, qty, order_type)
    click.echo(f'Order placed: {order}')

if __name__ == '__main__':
    cli()

