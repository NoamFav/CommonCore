/* SPDX-FileCopyrightText: 2026 Noam Favier */
/* SPDX-License-Identifier: Apache-2.0 */

#include "libnf.h"

char *nf_strjoin(char const *s1, char const *s2) {
  char *result;
  size_t len1;
  size_t len2;

  len1 = nf_strlen(s1);
  len2 = nf_strlen(s2);
  result = malloc(len1 + len2 + 1);
  if (!result)
    return (NULL);
  nf_strlcpy(result, s1, len1 + 1);
  nf_strlcat(result, s2, len1 + len2 + 1);
  return (result);
}
