/* SPDX-FileCopyrightText: 2026 Noam Favier */
/* SPDX-License-Identifier: Apache-2.0 */

#include "libnf.h"

static int nf_isspace(char c) {
  return (c == '\t' || c == '\n' || c == '\v' || c == '\f' || c == '\r' ||
          c == ' ');
}

int nf_atoi(const char *nptr) {
  int sign;
  long result;

  sign = 1;
  result = 0;
  while (nf_isspace(*nptr))
    nptr++;
  if (*nptr == '-' || *nptr == '+') {
    if (*nptr == '-')
      sign = -sign;
    nptr++;
  }
  while (nf_isdigit(*nptr)) {
    result = result * 10 + (*nptr - '0');
    nptr++;
  }
  return (result * sign);
}
