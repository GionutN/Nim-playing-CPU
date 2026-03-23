#include <iostream>
#include <cstdlib>

#define HEAPS 4
#define OPH 7

char heaps[HEAPS];
int num_round;
int lights_on;
int games[2];

#define TESTING 1

void print_game() {
	const char* names = "ABCD";
	for (int i = 0; i < HEAPS; i++) {
		std::cout << names[i] << ' ';
		for (char j = 0; j < heaps[i]; j++) {
			std::cout << '@';
		}
		std::cout << std::endl;
	}
}

void machine_move() {
	char num_2plus = 0;
	char num_ones = 0;
	for (int i = 0; i < HEAPS; i++) {
		if (heaps[i] > 1) {
			num_2plus++;
		}
		else if (heaps[i] == 1) {
			num_ones++;
		}
	}

	if (num_2plus == 0) {
		for (int i = 0; i < HEAPS; i++) {
			if (heaps[i] == 1) {
				heaps[i]--;
				break;
			}
		}
		lights_on--;

		return;
	}

	char X = 0;
	for (int i = 0; i < HEAPS; i++) {
		X ^= heaps[i];
	}

	if (X == 0) {
		for (int i = 0; i < HEAPS; i++) {
			if (heaps[i] > 1) {
				heaps[i]--;
				break;
			}
		}
		lights_on--;

		return;
	}

	num_ones &= 1;

	for (int i = 0; i < HEAPS; i++) {
		char nimheapsum = X ^ heaps[i];
		if (nimheapsum < heaps[i]) {
			if (num_2plus == 1) {
				if (nimheapsum == 1 && num_ones == 1) {
					nimheapsum = 0;
				}
				if (nimheapsum == 0 && num_ones == 0) {
					nimheapsum = 1;
				}
			}

			lights_on -= heaps[i] - nimheapsum;
			heaps[i] = nimheapsum;
			break;
		}
	}
}

void player_move() {
#if !TESTING
	std::string in;
	do {
		std::cin >> in;
	} while (in[0] < 'a' || in[0] > 'd');
	int i = in[0] - 'a';
	int n = in.size() % (heaps[i] + 1);
#else
	int i, n;
	do {
		i = rand() % HEAPS;
		n = rand() % (heaps[i] + 1);
	} while (heaps[i] == 0 || n == 0);
#endif
	lights_on -= n;
	heaps[i] -= n;
}

int main()
{
	int N = 100'000;
	srand(time(nullptr));
	num_round = 0;
	char op;
	do {
#if !TESTING
		std::cout << "Press e to exit or s to start" << std::endl;
		std::cin >> op;
#else
		op = 's';
#endif
		switch (op) {
		case 'e':
			break;
		case 's':
			lights_on = HEAPS * OPH;
			memset(heaps, OPH, HEAPS);
			num_round++;
#if !TESTING
			print_game();
			std::cout << '\n';
#endif
			while (true) {
				machine_move();
#if !TESTING
				print_game();
#endif
				if (!lights_on) {
#if !TESTING
					std::cout << "Win" << std::endl;
#else
					games[0]++;
#endif
					break;
				}
				player_move();
#if !TESTING
				std::cout << '\n';
				print_game();
#endif
				if (!lights_on) {
#if !TESTING
					std::cout << "Lose" << std::endl;
#else
					games[1]++;
#endif
					break;
				}
#if !TESTING
				std::cout << '\n';
#endif
			}
			break;
		default:
			std::cout << "Unkown command\n";
;			break;
		}
#if !TESTING
	} while (op != 'e');
#else
	} while (num_round < N);
	std::cout << (float)games[0] / N * 100.0f << "% won\n";
	std::cout << (float)games[1] / N * 100.0f << "% lost";
#endif
}
