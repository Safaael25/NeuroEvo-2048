from Agent import Agent
import copy
import wandb


if __name__ == '__main__':

    wandb.init(
        # Initialize Weights & Biases (wandb) project for experiment tracking
        project="2048 Evolution Algorithm ",

        # Track hyperparameters and run metadata
        config={
            "number of generations": 200,
            "generation size": 640,
            "mutation level": 0.3,
            "cross-over level": 0.5,
            "mutation description": "unchanged",
            "crossover description": "unchanged",
            "score method": "none - prioritize higher tile power"
        }
    )

    generation_size = 640
    # Create the initial generation (first population of agents/chromosomes)
    generation = [Agent() for _ in range(generation_size)]
    num_of_generation = 200

    # Iterate through all generations
    for generation_idx in range(num_of_generation):
        # Evaluate each individual (chromosome) in the generation
        for idx, chromosome in enumerate(generation):
            chromosome.fitness()  # update the fitness and game score

        # Sort individuals by fitness score (descending: best → worst)
        generation = sorted(generation, key=lambda x: x.fitness_score, reverse=True)

        # Log the best result of the current generation
        print("Best score of generation {} is {}".format(
            generation_idx, generation[0].game_score
        ))
        wandb.log({
            "Fitness Score": generation[0].fitness_score,
            "Game Score": generation[0].game_score
        })

        # --- Create the next generation ---

        # 1. Keep top 5 individuals unchanged
        # 2. Replicate the best 5 multiple times and apply mutation
        for idx in range(40, 240):
            child = generation[int(idx / 40) - 1]
            generation[idx] = copy.deepcopy(child)
            generation[idx].mutate(0.3)

        # 3. Apply crossover among the best 10 individuals
        for idx in range(240, 320):
            child = generation[idx - 240]
            generation[idx] = copy.deepcopy(child)
            parent_chrome_b = generation[idx - 239]
            generation[idx].crossover(parent_chrome_b, 0.5)

        # 4. Introduce completely new random individuals ("new blood")
        for idx in range(320, 640):
            generation[idx] = Agent()

    # End the wandb run
    wandb.finish()
