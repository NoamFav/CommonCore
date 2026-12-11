/* SPDX-FileCopyrightText: 2026 Noam Favier */
/* SPDX-License-Identifier: Apache-2.0 */

#include "libnf.h"

void nf_putnbr_fd(int n, int fd) {
  char c;
  long num;

  num = n;
  if (num < 0) {
    write(fd, "-", 1);
    num = -num;
  }
  if (num >= 10)
    nf_putnbr_fd(num / 10, fd);
  c = num % 10 + '0';
  write(fd, &c, 1);
}
