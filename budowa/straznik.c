/* Strażnik: gdy zniknie nośnik, z którego działa system, natychmiast gasi komputer.
   Cały siedzi w pamięci (mlockall), więc działa także wtedy, gdy pendrive'a już nie ma. */
#include <fcntl.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/mman.h>
#include <sys/stat.h>
#include <sys/sysmacros.h>
#include <unistd.h>
int main(void) {
	struct stat st; char p[128], a[64], b[64]; ssize_t n, m;
	if (stat("/run/live/medium", &st)) return 1;
	/* partycja -> cały dysk; płyta i obraz bez partycji nie mają katalogu nadrzędnego z diskseq */
	snprintf(p, sizeof p, "/sys/dev/block/%u:%u/diskseq", major(st.st_dev), minor(st.st_dev));
	if (access(p, R_OK)) snprintf(p, sizeof p, "/sys/dev/block/%u:%u/../diskseq", major(st.st_dev), minor(st.st_dev));
	int s = open("/proc/sysrq-trigger", O_WRONLY), f = open(p, O_RDONLY);
	if (s < 0 || f < 0 || (n = pread(f, a, sizeof a, 0)) <= 0) return 1;
	close(f); mlockall(MCL_CURRENT | MCL_FUTURE);
	printf("pilnuje: %s", p); fflush(stdout);
	for (int brak = 0;;) {
		usleep(200000);
		f = open(p, O_RDONLY); m = f < 0 ? -1 : pread(f, b, sizeof b, 0); if (f >= 0) close(f);
		brak = (m != n || memcmp(a, b, n)) ? brak + 1 : 0;
		if (brak >= 2) write(s, "o", 1);
	}
}
