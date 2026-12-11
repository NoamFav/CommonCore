/* SPDX-FileCopyrightText: 2026 Noam Favier */
/* SPDX-License-Identifier: Apache-2.0 */

#include "libnf.h"

void nf_putendl_fd(char *s, int fd) {
  nf_putstr_fd(s, fd);
  nf_putchar_fd('\n', fd);
}
