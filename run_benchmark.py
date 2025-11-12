import argparse, json, os
from utils.engine import run_benchmark, CATALOG
from agents import react_agent, reflexion_agent

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--tasks", default="benchmark/travel_tasks.json")
    p.add_argument("--agent", choices=["react", "reflexion"], required=True)
    args = p.parse_args()

    with open(args.tasks) as f:
        tasks = json.load(f)

    agent_fn = react_agent.run if args.agent == "react" else reflexion_agent.run
    success_rate, avg_latency_ms, _ = run_benchmark(agent_fn, tasks, CATALOG)
    print(f"success_rate={success_rate:.2f}")
    print(f"avg_latency_ms={avg_latency_ms:.2f}")

if __name__ == "__main__":
    main()
